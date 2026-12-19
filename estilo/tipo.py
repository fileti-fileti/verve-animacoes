"""tipo.py — mini-tipógrafo de equações em cairo (Avenir Next Medium), para as cenas com equações no vídeo.

Árvore de nós:
    T("F = ma")                 texto; letras (latinas e gregas) em itálico, números e operadores em pé
    T("eV", it=False)           força o estilo (it=True/False)
    Frac(num, den)              fração (barra no eixo matemático)
    Idx(base, sub=, sup=)       subscrito e/ou expoente (o subscrito é desenhado à mão: a fonte não tem "₀")
    Seq(a, b, ...)              concatenação; strings soltas viram T
    Esp(k)                      espaço de k em
    Par(conteudo)               parênteses que crescem na vertical até cobrir o conteúdo (frações)
Todo nó aceita id= (nome do termo, herdado pelos filhos) e cor= (herdada).

    eq = Equacao(Seq(T("F", id="F", cor=GOLD), " = ", T("m", id="m"), T("a", id="a")), tam=64)
    eq.draw(cr, x, y, ha="c", a=1.0, termos={"F": dict(a=0.5, glow=1.0, cor=GOLD, dx=0, dy=0, s=1.0)})
    eq.centro("F", x, y, ha)                     # centro do termo na tela (para ligar a outros elementos)
    voar(cr, eqA, "a", posA, eqB, "v2r", posB, k)    # um termo voa de uma equação para a outra

y é a altura do EIXO matemático (meio do sinal de igual): equações empilhadas alinham pelo "=", e o eixo
fica no mesmo lugar com ou sem frações.
"""
import math
import cairo
from .base import hexc, lerp

FONTE = "Avenir Next Medium"
FONTE_GLIFO = {"π": "Helvetica Neue Medium",    # o π da Avenir parece um "п"; o da Helvetica Neue combina com ela
               "→": "STIX Two Math"}            # a Avenir não tem "→"; a da STIX tem o peso e a altura do "="
CINZA_EQ = hexc("#6c6c6c")                       # cor padrão das equações (a mesma das equações da edição)
EIXO = 0.303         # altura do eixo matemático acima da linha de base (em tam): meio do "=" na Avenir Next
_GREGO_PE = set("π")                       # constantes gregas em pé (ISO)
_OPS = {"=": 0.30, "+": 0.24, "−": 0.24, "·": 0.14, "×": 0.20, "→": 0.32, "≈": 0.30}


def _italico(ch):
    if ch in _GREGO_PE: return False
    return ch.isalpha() or ch == "ħ"


# ---------------------------------------------------------------- nós
class No:
    def __init__(self, id=None, cor=None): self.id, self.cor = id, cor


class T(No):
    def __init__(self, s, it=None, id=None, cor=None):
        super().__init__(id, cor); self.s, self.it = s, it


class Esp(No):
    def __init__(self, k): super().__init__(); self.k = k


class Seq(No):
    def __init__(self, *itens, id=None, cor=None):
        super().__init__(id, cor); self.itens = [T(i) if isinstance(i, str) else i for i in itens]


class Frac(No):
    def __init__(self, num, den, id=None, cor=None):
        super().__init__(id, cor)
        self.num = T(num) if isinstance(num, str) else num
        self.den = T(den) if isinstance(den, str) else den


class Idx(No):
    def __init__(self, base, sub=None, sup=None, id=None, cor=None):
        super().__init__(id, cor)
        f = lambda v: T(v) if isinstance(v, str) else v
        self.base, self.sub, self.sup = f(base), f(sub), f(sup)


class Par(No):
    def __init__(self, conteudo, id=None, cor=None):
        super().__init__(id, cor); self.c = T(conteudo) if isinstance(conteudo, str) else conteudo


# ---------------------------------------------------------------- layout
class _Caixa:
    """Resultado do layout: itens relativos à origem (x = 0, y = linha de base), largura e extensão vertical."""
    def __init__(self): self.itens, self.w, self.top, self.bot, self.ital = [], 0.0, 0.0, 0.0, False

    def add(self, outra, dx, dy):
        for it in outra.itens:
            it = dict(it); it["x"] += dx; it["y"] += dy; self.itens.append(it)
        self.top = min(self.top, outra.top + dy); self.bot = max(self.bot, outra.bot + dy)


def _fonte(cr, it, px, fam=None, sy=1.0):
    cr.select_font_face(fam or FONTE, cairo.FONT_SLANT_ITALIC if it else cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
    if sy == 1.0: cr.set_font_size(px)
    else: cr.set_font_matrix(cairo.Matrix(px, 0, 0, px * sy, 0, 0))     # glifo esticado na vertical (parênteses)


def _layout(cr, no, px, id, cor):
    id = no.id or id; cor = no.cor or cor
    c = _Caixa()
    if isinstance(no, Esp):
        c.w = no.k * px
    elif isinstance(no, T):
        x = 0.0
        # quebra em pedaços: operadores (com espaço) e corridas de mesmo estilo
        runs = []
        for i, ch in enumerate(no.s):
            if ch == " ": continue
            if ch == "\u2009":                                 # espaço fino explícito (ex.: "13,6 eV")
                runs.append(["", False, 0.10]); continue
            if ch in _OPS:
                anterior_op = runs and runs[-1][2] is not None
                unario = ch == "−" and (anterior_op or i == 0)      # "−" no início do termo = sinal
                runs.append([ch, False, 0.0 if unario else _OPS[ch], FONTE_GLIFO.get(ch)]); continue
            it = _italico(ch) if no.it is None else no.it
            if ch in FONTE_GLIFO: runs.append([ch, False, None, FONTE_GLIFO[ch]]); continue
            if runs and runs[-1][2] is None and runs[-1][1] == it and len(runs[-1]) == 3: runs[-1][0] += ch
            else: runs.append([ch, it, None])
        for k, run in enumerate(runs):
            s, it, esp = run[:3]; fam = run[3] if len(run) > 3 else None
            if esp: x += esp * px
            if k > 0 and runs[k - 1][1] and not it and not esp: x += 0.06 * px   # correção itálica
            _fonte(cr, it, px, fam); e = cr.text_extents(s)
            c.itens.append(dict(tipo="t", s=s, it=it, px=px, x=x, y=0.0, id=id, cor=cor, fam=fam))
            c.top = min(c.top, e.y_bearing); c.bot = max(c.bot, e.y_bearing + e.height)
            x += e.x_advance
            if esp: x += esp * px
        c.w = x; c.ital = bool(runs) and runs[-1][1] and not runs[-1][2]
    elif isinstance(no, Seq):
        x = 0.0
        b = None
        for filho in no.itens:
            b = _layout(cr, filho, px, id, cor)
            c.add(b, x, 0.0); x += b.w
        c.w = x; c.ital = b.ital if b else False
    elif isinstance(no, Frac):
        n = _layout(cr, no.num, px, id, cor); d = _layout(cr, no.den, px, id, cor)
        gap, esp, pad = 0.14 * px, 0.055 * px, 0.08 * px
        w = max(n.w, d.w) + 2 * pad
        ax = -EIXO * px                                      # y do eixo (linha de base = 0, y para baixo)
        c.add(n, (w - n.w) / 2, ax - esp / 2 - gap - n.bot)
        c.add(d, (w - d.w) / 2, ax + esp / 2 + gap - d.top)
        c.itens.append(dict(tipo="r", x=0.0, y=ax - esp / 2, w=w, h=esp, id=id, cor=cor))
        m = 0.09 * px                                        # respiro dos dois lados (frações vizinhas)
        c.w = w + 2 * m
        for it in c.itens: it["x"] += m
    elif isinstance(no, Idx):
        b = _layout(cr, no.base, px, id, cor)
        c.add(b, 0.0, 0.0); x = b.w; wmax = 0.0
        ic = 0.0                                             # o avanço da itálica já inclui a inclinação
        if no.sup is not None:
            s = _layout(cr, no.sup, 0.62 * px, id, cor)
            dy = b.top + 0.30 * px if isinstance(no.base, Frac) else -0.42 * px     # sobre fração: no topo dela
            c.add(s, x + ic, dy); wmax = max(wmax, s.w + ic)
        if no.sub is not None:
            s = _layout(cr, no.sub, 0.62 * px, id, cor)
            c.add(s, x - (0.04 * px if b.ital else 0.0), 0.22 * px); wmax = max(wmax, s.w)
        c.w = x + wmax + 0.03 * px
    elif isinstance(no, Par):
        b = _layout(cr, no.c, px, id, cor)
        _fonte(cr, False, px); e = cr.text_extents("(")
        sy = max(1.0, 1.10 * (b.bot - b.top) / e.height)          # cobre o conteúdo com 10% de folga
        yc = (b.top + b.bot) / 2
        y = yc - (e.y_bearing + e.height / 2) * sy                  # centro do glifo no centro do conteúdo
        x = 0.0
        for k, ch in enumerate("()"):
            _fonte(cr, False, px); ec = cr.text_extents(ch)
            c.itens.append(dict(tipo="t", s=ch, it=False, px=px, x=x, y=y, id=id, cor=cor, fam=None, sy=sy))
            c.top = min(c.top, y + ec.y_bearing * sy); c.bot = max(c.bot, y + (ec.y_bearing + ec.height) * sy)
            x += ec.x_advance + 0.03 * px
            if k == 0: c.add(b, x, 0.0); x += b.w + 0.03 * px
        c.w = x
    return c


class Equacao:
    def __init__(self, raiz, tam=64, cor=CINZA_EQ):
        self.raiz = Seq(raiz) if isinstance(raiz, str) else raiz
        self.tam, self.cor = tam, cor
        surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, 4, 4)
        self.c = _layout(cairo.Context(surf), self.raiz, tam, None, cor)
        self.w = self.c.w

    # ----- geometria
    def origem(self, x, y, ha="c"):
        """Canto esquerdo da linha de base, dado o eixo (x, y) e o alinhamento horizontal."""
        x0 = x - {"c": self.w / 2, "l": 0.0, "r": self.w}[ha]
        return x0, y + EIXO * self.tam

    def caixa(self, id, x, y, ha="c"):
        """(x0, y0, x1, y1) do termo id (ou grupo de ids) na tela, pelas métricas de tinta."""
        ids = _grupo(id)
        ox, oy = self.origem(x, y, ha)
        surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, 4, 4); cr = cairo.Context(surf)
        xs, ys = [], []
        for it in self.c.itens:
            if it["id"] not in ids: continue
            if it["tipo"] == "t":
                _fonte(cr, it["it"], it["px"], it.get("fam"), it.get("sy", 1.0)); e = cr.text_extents(it["s"])
                xs += [it["x"] + e.x_bearing, it["x"] + e.x_bearing + e.width]      # (já na escala do glifo)
                ys += [it["y"] + e.y_bearing, it["y"] + e.y_bearing + e.height]
            else:
                xs += [it["x"], it["x"] + it["w"]]; ys += [it["y"], it["y"] + it["h"]]
        if not xs: raise KeyError(id)
        return ox + min(xs), oy + min(ys), ox + max(xs), oy + max(ys)

    def centro(self, id, x, y, ha="c"):
        x0, y0, x1, y1 = self.caixa(id, x, y, ha); return (x0 + x1) / 2, (y0 + y1) / 2

    def grupo(self, ids, **o):
        """termos para um grupo de ids com a mesma sobreposição (ex.: eq.grupo(("Fc", "r"), a=0.5))."""
        return {i: dict(o) for i in _grupo(ids)}

    def ids(self): return list(dict.fromkeys(it["id"] for it in self.c.itens if it["id"]))

    # ----- desenho
    def draw(self, cr, x, y, ha="c", a=1.0, termos=None, so=None, glow=0.0):
        """termos: {id: dict(a, cor, glow, dx, dy, s, c)} sobrepõe opacidade, cor, brilho, deslocamento e escala
        (em torno do centro do termo). so: desenha só esses ids. glow: brilho global (0 = traço limpo)."""
        if a <= 0.005: return
        termos = termos or {}
        ox, oy = self.origem(x, y, ha)
        centros = {}
        for it in self.c.itens:
            id = it["id"]
            if so is not None and id not in so: continue
            o = termos.get(id, {})
            al = a * o.get("a", 1.0)
            if al <= 0.005: continue
            s, dx, dy = o.get("s", 1.0), o.get("dx", 0.0), o.get("dy", 0.0)
            cr.save()
            if s != 1.0:
                if "c" in o: cx, cy = o["c"]                 # centro comum (grupo de termos)
                else:
                    if id not in centros: centros[id] = self.centro(id, x, y, ha)
                    cx, cy = centros[id]
                cr.translate(cx + dx, cy + dy); cr.scale(s, s); cr.translate(-cx, -cy)
            else:
                cr.translate(dx, dy)
            _item(cr, it, ox, oy, o.get("cor", it["cor"]), al, o.get("glow", glow))
            cr.restore()


def _item(cr, it, ox, oy, cor, a, glow):
    cr.new_path()
    if it["tipo"] == "t":
        _fonte(cr, it["it"], it["px"], it.get("fam"), it.get("sy", 1.0))
        cr.move_to(ox + it["x"], oy + it["y"]); cr.text_path(it["s"])
    else:
        r = it["h"] / 2
        x0, y0, w = ox + it["x"], oy + it["y"], it["w"]
        cr.new_sub_path(); cr.arc(x0 + r, y0 + r, r, math.pi / 2, 1.5 * math.pi)
        cr.arc(x0 + w - r, y0 + r, r, -math.pi / 2, math.pi / 2); cr.close_path()
    if glow > 0:
        path = cr.copy_path()
        cr.set_line_join(cairo.LINE_JOIN_ROUND)
        px = it.get("px", 64)
        for lw, k in ((0.22 * px, 0.035), (0.11 * px, 0.07)):
            cr.new_path(); cr.append_path(path)
            cr.set_source_rgba(*cor, a * k * glow); cr.set_line_width(lw); cr.stroke()
        cr.new_path(); cr.append_path(path)
    cr.set_source_rgba(*cor, a); cr.fill()


def _grupo(id): return {id} if isinstance(id, str) or id is None else set(id)


def voar(cr, eqA, idA, posA, eqB, idB, posB, k, a=1.0, cor=None, glow=0.0, arco=0.0, mesmo=None):
    """Termo (ou grupo de ids) idA de eqA (em posA = (x, y, ha)) voando até o lugar do termo idB de eqB (em posB).
    k: 0 -> 1 (aplique smooth antes). Até k = 0,5 desenha o termo de A; depois, o de B (troca suave):
    se idA e idB forem o mesmo símbolo, a troca é invisível; se diferentes, vira um morfismo por crossfade.
    mesmo: True = mesmo símbolo com ids diferentes (só a cópia de A viaja, sem crossfade); padrão: idA == idB.
    arco: desvio lateral do caminho (px, positivo = para cima), para o voo não ser em linha reta."""
    if a <= 0.005: return
    ca = eqA.centro(idA, *posA); cb = eqB.centro(idB, *posB)
    p = lerp(ca, cb, k); p = (p[0], p[1] - arco * 4 * k * (1 - k))
    wa = eqA.caixa(idA, *posA); wb = eqB.caixa(idB, *posB)
    ha_, hb_ = max(wa[3] - wa[1], 1), max(wb[3] - wb[1], 1)
    if mesmo is None: mesmo = idA == idB
    xa = 1 - _sm((k - 0.35) / 0.3); xb = _sm((k - 0.35) / 0.3)
    if mesmo: xa, xb = 1.0, 0.0
    if mesmo and eqA.tam == eqB.tam: sa_ = sb_ = 1.0       # mesmo termo, mesmo corpo: só translada
    elif mesmo:
        sa_ = 1 + (hb_ / ha_ - 1) * k; sb_ = 1.0    # mesmo símbolo em corpos diferentes: A vai ao corpo de B
    else:
        sa_ = 1.0; sb_ = 0.6 + 0.4 * k              # morfismo: A voa no próprio tamanho, B nasce em 60% e cresce
    xc = {"cor": cor} if cor else {}
    eqA.draw(cr, *posA, a=a * xa, so=_grupo(idA), glow=glow,
             termos=eqA.grupo(idA, dx=p[0] - ca[0], dy=p[1] - ca[1], s=sa_, c=ca, **xc))
    eqB.draw(cr, *posB, a=a * xb, so=_grupo(idB), glow=glow,
             termos=eqB.grupo(idB, dx=p[0] - cb[0], dy=p[1] - cb[1], s=sb_, c=cb, **xc))


def _sm(x):
    x = min(max(x, 0.0), 1.0); return x * x * (3 - 2 * x)


# ------------------------------------------------------------------ texto das artes (preferência do Eudão, 2026-12-19)
# Fora das equações: SEMPRE caixa alta, nunca bold/black nem itálico. Pesos: medium (títulos, ênfase, nomes),
# light (subtítulos, notas de rodapé). "heavy" (Avenir Heavy clássica) só para destaque pontual: a Avenir Next
# Heavy lê como black (recusada pelo Eudão). A Avenir Next não tem Light: vem da Avenir Light (mesmo desenho).
PESOS = {"heavy": "Avenir Heavy", "medium": "Avenir Next Medium", "light": "Avenir Light"}


def caixa_alta(cr, s, x, y, tam, peso="medium", cor=CINZA_EQ, a=1.0, ha="c", esp=0.06):
    """Texto em CAIXA ALTA com espaçamento entre letras de esp·tam. y = linha de base. Devolve a largura."""
    s = s.upper()
    cr.select_font_face(PESOS[peso], cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); cr.set_font_size(tam)
    adv = [cr.text_extents(ch).x_advance for ch in s]
    w = sum(adv) + esp * tam * (len(s) - 1)
    x0 = x - {"c": w / 2, "l": 0.0, "r": w}[ha]
    cr.set_source_rgba(*cor, a)
    for ch, d in zip(s, adv):
        cr.move_to(x0, y); cr.show_text(ch); x0 += d + esp * tam
    cr.new_path(); return w
