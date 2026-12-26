"""Vídeo 10 (spin), Stern–Gerlach, partes 2–4: uma linha do tempo contínua de 24 a 87 s (continua spin_03_sg_aparato),
renderizada em três fatias que emendam. Mesmo aparato e paleta da parte 1. Sem texto. Fundo branco.
Tempos (global) estimados pelas sílabas da narração (~7,4 sílabas/s, pausas de 0,25/0,45/0,8 s).

sg_campo (spin_04, 24,0–45,0)
    24,0      a lupa da parte 1 fecha; fita e marcas antigas somem
    25,9      "eles lançaram um feixe de átomos de prata": a fita sai de novo do forno (230 px/s)
    28,4–30,6 "uma região onde havia um campo magnético especialmente projetado": a fita entra no ímã; as linhas de
              campo se desenham na face do ímã (como na figura de referência)
    31,2–32,8 a câmera vira de frente para a face (corte); forno, colimador e placa somem
    32,4      "não era uniforme": as linhas se acendem (densas na lâmina, esparsas no sulco)
    34,1      "intensidade aumentava ao longo de uma direção": tom de |B| no vão + seta dourada do gradiente
    36,8–38,0 zoom no vão; 37,6 o átomo-ímã aparece (N para cima)
    38,8/39,4 força no polo N (para cima, campo mais forte) / no polo S (para baixo, mais fraca)
    40,4      a resultante (dourada) nasce: a diferença das duas
    42,3–44,7 "dependendo de como seus momentos magnéticos estão orientados": o ímã gira 180°; a resultante
              encolhe, zera na horizontal e se inverte
sg_classico (spin_05, 45,0–65,5)
    45,0–46,8 volta à vista oblíqua; 46,0 átomos-ímã com orientações ao acaso saem do forno
    49,6      começam a chegar: faixa contínua na placa; 49,4 lupa na placa (cada ímã chega com a sua orientação)
    53,4      "bastante para cima": trajetória e ímã N↑ em destaque; 55,3 "para baixo": N↓
    56,4/57,0/57,6 intermediários (μ_z = ½, 0, −½)
    59,6      "de acordo com a mecânica clássica": contorno da faixa
    63,4      "Mas não foi o que eles observaram": a faixa vira fantasma tracejado + ✗ (63,8)
sg_observado (spin_06, 65,5–87,0)
    65,5      o ✗ e os pontos clássicos somem (o contorno tracejado fica como fantasma)
    66,0      objetos quânticos saem do forno (espaçados, depois acelerando); no ímã cada um se abre em dois lóbulos
    69,6      primeiras chegadas: um lóbulo vira ímã alinhado (N↑ em cima, N↓ embaixo), o outro some
    75,4      seta do campo B (para cima) na lupa; 76,2 destaque: N↑ (a favor do campo)
    78,5      destaque: N↓ (contra o campo); 80,2 "Não havia meio-termo": o fantasma clássico pulsa, vazio no meio
    81,0–81,7 a lupa fecha; 81,4 a fita (o feixe como um todo) volta; 81,7 halo no trecho único
    83,6      halo nos dois ramos ("dividido nitidamente em dois")

Física: F = ∇(μ·B) ≈ μ_z (∂B_z/∂z) ẑ. Campo do corte: Laplace 2D (SOR) com as peças como equipotenciais (sulco N = 1,
lâmina S = 0, B para cima) e queda linear de potencial na culatra (bobina). Forças nos polos (modelo de polos):
componente vertical de q·B em cada polo; a resultante é a soma literal. A componente horizontal média é nula porque μ
precessiona em torno de B (por isso só F_z aparece). Clássico: μ isotrópico ⇒ μ_z uniforme em [−μ, μ] ⇒ faixa
contínua. Quântico: dois lóbulos (μ_z = ±μ), um deles detectado.
Exageros: deflexão ~10³× (real ≈ 0,2 mm); o átomo-ímã do corte tem 40 px num vão de ~120 px (um átomo real é
~10⁻⁷ vezes o vão; sem o exagero a diferença de campo entre os polos seria invisível); ±15 % na deflexão pela
distribuição de velocidades; voo livre até a placa.
Uso:
    .venv/bin/python cenas/07_spin/sg_experimento.py sg_campo renders/07_spin/spin_04_sg_campo.mp4
    .venv/bin/python cenas/07_spin/sg_experimento.py sg_campo previews/sge --frames 29,35.5,40.8   (tempo GLOBAL)
"""
import sys, os
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI); sys.path.insert(0, os.path.join(AQUI, "..", "05_sommerfeld"))
from sg_aparato import *
from sg_aparato import camera as camera1
from zeeman_stark import errado

TV = (XP0 - XO1) / V_F                      # voo forno → placa (3,6 s)


def sv(x): x = np.clip(x, 0, 1); return x * x * (3 - 2 * x)


def fx(t, a, b): return smooth((t - a) / (b - a))     # rampa 0 → 1


def janela(t, a0, a1, b0, b1): return fx(t, a0, a1) * (1 - fx(t, b0, b1))


# ------------------------------------------------------------------ câmera (ψ, φ, escala, centro x, y, z)
C1 = (-32.0, 22.0, 1.03, -150.0, 0.0, 62.0)          # = parte 1 em t = 24
C1B = (-36.0, 23.0, 1.06, -110.0, 0.0, 45.0)
FACE = (-90.0, 0.0, 2.4, XI1, 0.0, -2.0)
ZOOM = (-90.0, 0.0, 4.0, XI1, 0.0, -10.0)
OBL = (-39.5, 23.5, 1.0, -150.0, 0.0, 62.0)          # = teste dos objetos quânticos
OBL_F = (-35.0, 22.5, 0.98, -150.0, 0.0, 62.0)
CAM = [(24.0, C1), (31.2, C1B), (32.8, FACE), (36.8, FACE), (38.0, ZOOM), (45.0, ZOOM), (46.8, OBL), (81.0, OBL),
       (87.0, OBL_F)]


def cam(t):
    if t <= CAM[0][0]: S0 = S1 = CAM[0][1]; k = 0.0
    elif t >= CAM[-1][0]: S0 = S1 = CAM[-1][1]; k = 1.0
    else:
        for (t0, S0), (t1, S1) in zip(CAM, CAM[1:]):
            if t < t1: break
        k = smooth((t - t0) / (t1 - t0))
    psi = S0[0] + (S1[0] - S0[0]) * k; phi = S0[1] + (S1[1] - S0[1]) * k
    s = S0[2] * (S1[2] / S0[2]) ** k
    c = [S0[3 + i] + (S1[3 + i] - S0[3 + i]) * k for i in range(3)]
    return Proj(math.radians(psi), math.radians(phi), s, c)


# ------------------------------------------------------------------ campo do corte (Laplace 2D)
def dentro_poly(Y, Z, poly):
    ins = np.zeros(np.shape(Y), bool)
    for (y1, z1), (y2, z2) in zip(poly, poly[1:] + poly[:1]):
        c = ((z1 > Z) != (z2 > Z)) & (Y < (y2 - y1) * (Z - z1) / (z2 - z1 + 1e-12) + y1)
        ins ^= c
    return ins


POLY_N = [p for p in PECAS if p[0] == "imaN"][0][3]
POLY_S = [p for p in PECAS if p[0] == "imaS"][0][3]


class Campo:
    H = 2.0
    Y0, Y1, Z0, Z1 = -300.0, 120.0, -190.0, 190.0

    def __init__(self, nlin=15):
        h = self.H
        self.ys = np.arange(self.Y0, self.Y1 + 1e-6, h); self.zs = np.arange(self.Z0, self.Z1 + 1e-6, h)
        Y, Z = np.meshgrid(self.ys, self.zs)
        n_ = dentro_poly(Y, Z, POLY_N); s_ = dentro_poly(Y, Z, POLY_S)
        self.cond = n_ | s_
        phi = np.where(n_, 1.0, np.where(s_, 0.0, 0.5))
        culatra = self.cond & (Y >= 80) & (Z > -60) & (Z < 70)
        phi[culatra] = np.clip((70 - Z[culatra]) / 130, 0, 1)        # bobina: queda linear na culatra
        nz, ny = phi.shape
        par = (np.add.outer(np.arange(nz), np.arange(ny)) % 2) == 0
        livres = [par & ~self.cond, ~par & ~self.cond]
        for _ in range(3000):
            for m in livres:
                p = np.pad(phi, 1, mode="edge")
                viz = 0.25 * (p[:-2, 1:-1] + p[2:, 1:-1] + p[1:-1, :-2] + p[1:-1, 2:])
                phi[m] += 1.94 * (viz[m] - phi[m])
        gz, gy = np.gradient(phi, h)
        self.Bz, self.By = -gz, -gy
        self.Bz[self.cond] = 0.0; self.By[self.cond] = 0.0
        self.B0 = self.at(0.0, ZC)[1]
        self.linhas = self.tracar(nlin)
        self.img = self.imagem(Y)

    def at(self, y, z):
        fy = (y - self.Y0) / self.H; fz = (z - self.Z0) / self.H
        j = min(max(int(math.floor(fy)), 0), len(self.ys) - 2); i = min(max(int(math.floor(fz)), 0), len(self.zs) - 2)
        a, b = fy - j, fz - i
        def bl(M): return M[i, j] * (1 - a) * (1 - b) + M[i, j + 1] * a * (1 - b) + M[i + 1, j] * (1 - a) * b + M[i + 1, j + 1] * a * b
        return bl(self.By), bl(self.Bz)

    def no_polo(self, y, z):
        j = int(round((y - self.Y0) / self.H)); i = int(round((z - self.Z0) / self.H))
        if not (0 <= i < len(self.zs) and 0 <= j < len(self.ys)): return True
        return bool(self.cond[i, j])

    def seguir(self, y, z, sg, h=1.0, nmax=1500):
        pts = []
        for _ in range(nmax):
            by, bz = self.at(y, z); n = math.hypot(by, bz)
            if n < 1e-9: break
            ym, zm = y + 0.5 * h * sg * by / n, z + 0.5 * h * sg * bz / n
            by, bz = self.at(ym, zm); n = math.hypot(by, bz)
            if n < 1e-9: break
            y, z = y + h * sg * by / n, z + h * sg * bz / n
            pts.append((y, z))
            if self.no_polo(y, z): break
        return pts

    def tracar(self, n):
        yy = np.linspace(-104, 74, 357)
        bz = np.array([max(self.at(y, ZC)[1], 0.0) for y in yy])
        F = np.concatenate([[0.0], np.cumsum(0.5 * (bz[1:] + bz[:-1]) * np.diff(yy))])
        out = []
        for y0 in np.interp((np.arange(n) + 0.5) / n * F[-1], F, yy):
            out.append(np.array(self.seguir(y0, ZC, -1)[::-1] + [(y0, ZC)] + self.seguir(y0, ZC, +1)))
        return out                                             # do N (sulco) para o S (lâmina)

    def imagem(self, Y):
        mag = np.hypot(self.By, self.Bz) / self.B0
        borda = sv((Y + 290) / 80) * sv((76 - Y) / 10)                   # o campo de franja decai sozinho
        A = np.clip(0.16 * mag, 0, 0.42) * (~self.cond) * borda
        nz, ny = mag.shape
        arr = np.zeros((nz, ny, 4), np.uint8)
        for c, v in zip((0, 1, 2), (TEAL[2], TEAL[1], TEAL[0])): arr[..., c] = np.round(255 * v * A).astype(np.uint8)
        arr[..., 3] = np.round(255 * A).astype(np.uint8)
        self._arr = np.ascontiguousarray(arr)
        return cairo.ImageSurface.create_for_data(memoryview(self._arr).cast("B"), cairo.FORMAT_ARGB32, ny, nz, ny * 4)

    def pinta(self, cr, P, x, a):
        if a <= 0.01: return
        H = self.H
        O = P((x, self.Y0 - H / 2, self.Z0 - H / 2)); Ey = P((x, self.Y0 + H / 2, self.Z0 - H / 2)); Ez = P((x, self.Y0 - H / 2, self.Z0 + H / 2))
        m = cairo.Matrix(Ey[0] - O[0], Ey[1] - O[1], Ez[0] - O[0], Ez[1] - O[1], O[0], O[1])
        cr.save(); cr.transform(m); cr.set_source_surface(self.img, 0, 0)
        cr.get_source().set_filter(cairo.FILTER_BILINEAR); cr.paint_with_alpha(a); cr.restore()


# ------------------------------------------------------------------ objeto quântico (igual ao teste aprovado)
NUV_A = BLUES[3]; NUV_P = (BLUES[1], BLUES[2])


def nuvem(cr, x, y, r, a, t, seed):
    if a <= 0.01 or r < 0.5: return
    rng = np.random.default_rng(seed)
    n = 26
    g = rng.normal(0, 0.40, (n, 2)); w = rng.uniform(2.0, 4.5, (n, 2)); ph = rng.uniform(0, 2 * math.pi, (n, 2))
    rr = rng.uniform(0.09, 0.17, n); cor = rng.integers(0, 2, n)
    p = g + 0.22 * np.sin(w * t + ph)
    rg = cairo.RadialGradient(x, y, 0, x, y, 1.2 * r)
    rg.add_color_stop_rgba(0, *NUV_A, 0.55 * a); rg.add_color_stop_rgba(0.55, *NUV_A, 0.28 * a); rg.add_color_stop_rgba(1, *NUV_A, 0)
    cr.arc(x, y, 1.2 * r, 0, 2 * math.pi); cr.set_source(rg); cr.fill()
    for (u, v), ri, ci in zip(p, rr, cor):
        cr.arc(x + r * u, y + r * v, max(0.6, r * ri), 0, 2 * math.pi)
        cr.set_source_rgba(*NUV_P[ci], 0.6 * a); cr.fill()


def caminho(cr, pts):
    cr.move_to(*pts[0])
    for p in pts[1:]: cr.line_to(*p)


# ------------------------------------------------------------------ cena
T_C0, DT_C, T_C1 = 46.0, 0.1, 59.0                  # emissão clássica
T_Q0, T_Q1, DT_Q = 66.0, 80.6, 0.08                 # emissão quântica
DESTAQUES_C = [(53.4, 1.0), (55.3, -1.0), (56.4, 0.5), (57.0, 0.0), (57.6, -0.5)]   # (início, μ_z/μ)
CL2, RL2, M2 = (1480.0, 290.0), 225.0, 2.9           # lupa da placa


class Experimento(Aparato):
    INI, DUR = 24.0, 63.0

    def __init__(self):
        super().__init__()
        self.campo = Campo()
        rng = np.random.default_rng(21)
        # clássicos: μ isotrópico
        self.tc = np.arange(T_C0, T_C1, DT_C); n = len(self.tc)
        self.cz = rng.uniform(-1, 1, n); ph = rng.uniform(0, 2 * math.pi, n)
        sz = np.sqrt(1 - self.cz ** 2)
        self.mu = np.stack([sz * np.cos(ph), sz * np.sin(ph), self.cz], -1)
        self.yc = rng.uniform(-0.85 * W, 0.85 * W, n); self.kc = rng.uniform(0.85, 1.15, n)
        self.tac = self.tc + TV
        # quânticos
        te, dt = [T_Q0], 0.6
        while te[-1] < T_Q1:
            dt = max(DT_Q, dt * 0.85); te.append(te[-1] + dt)
        self.tq = np.array(te); m = len(self.tq)
        self.yq = rng.uniform(-0.85 * W, 0.85 * W, m); self.kq = rng.uniform(0.85, 1.15, m)
        self.sq = np.where(rng.uniform(0, 1, m) < 0.5, 1, -1)
        self.taq = self.tq + TV
        n_lento = int(np.sum(np.diff(self.tq) > DT_Q + 1e-9)) + 1
        self.evq = np.array([i < n_lento or i % 3 == 0 for i in range(m)])
        self.dest = {}
        for tt, sg in ((76.2, 1), (78.5, -1)):
            i = int(np.argmin(np.abs(self.taq - tt)))
            self.sq[i] = sg; self.evq[i] = True; self.yq[i] = 0.25 * W * sg; self.kq[i] = 1.0; self.dest[i] = tt

    # -------------------------------------------------------------- ganchos do aparato
    def camera(self, t): return cam(t)

    def t_montagem(self, t): return 30.0

    def a_grupo(self, grupo, t):
        if grupo in ("forno", "colim"): return 1 - janela(t, 31.2, 32.2, 45.2, 46.2)
        if grupo == "placa": return 1 - janela(t, 31.0, 31.8, 45.4, 46.2)
        return 1.0

    def zl(self, y, k, mz): return ZC + mz * D * k * float(f_y(y))

    # -------------------------------------------------------------- feixe (fita, ímãs clássicos, nuvens)
    def feixe(self, cr, P, t, xa, xb):
        a1 = 1 - (1 - 0.8) ** 0.5
        def fita(xf, al):
            x1 = min(xb, xf)
            if x1 <= xa or al <= 0.01: return
            if xa < XI0: self.fita(cr, P, xa, min(x1, XI0), 0, 0.8 * al)
            if x1 > XI0:
                for sg in (1, -1): self.fita(cr, P, max(xa, XI0), x1, sg, a1 * al)
        fita(XP0 + 1e4, 1 - fx(t, 24.2, 25.2))                                   # fita da parte 1
        fita(XO1 + 230.0 * (t - 25.9), 1 - fx(t, 31.6, 32.4))                    # relançamento
        fita(XP0 + 1e4, 0.65 * fx(t, 81.4, 82.2))                                # o feixe como um todo (fim)
        # ímãs clássicos
        for i, te in enumerate(self.tc):
            x = XO1 + V_F * (t - te)
            if not (xa <= x < xb) or x < XO1 or x >= XP0: continue
            c = np.array([x, self.yc[i], ZC + self.cz[i] * self.kc[i] * float(z_def(x)) * float(f_y(self.yc[i]))])
            u = self.mu[i] * 13.0
            (xs, ys, _), (xn, yn, _) = P(c - u), P(c + u)
            ima_barra(cr, xs, ys, xn, yn, 7.0 * P.s, smooth((x - XO1) / 40.0))
        # nuvens
        r = 13.0 * P.s; aq = 1 - fx(t, 81.4, 82.4)
        for i, te in enumerate(self.tq):
            x = XO1 + V_F * (t - te)
            if not (xa <= x < xb) or x < XO1 or x >= XP0: continue
            a = smooth((x - XO1) / 40.0) * aq
            if x < XI0:
                X, Y, _ = P((x, self.yq[i], ZC)); nuvem(cr, X, Y, r, a, t, 1000 + i)
            else:
                dz = float(z_def(x)) * self.kq[i] * float(f_y(self.yq[i]))
                al = a * (1 - 0.35 * smooth(dz / 14.0))
                for sg in (1, -1):
                    X, Y, _ = P((x, self.yq[i], ZC + sg * dz)); nuvem(cr, X, Y, r, al, t, 1000 + i + 500 * sg)
        # halos do fim: trecho único, depois os dois ramos
        if xa >= XC0:
            h1 = janela(t, 81.7, 82.3, 83.0, 83.6); h2 = janela(t, 83.6, 84.2, 85.8, 86.6)
            if h1 > 0.01:
                xs_ = np.linspace(XC1, XI0, 30)
                pts = [P((x, 0.0, ZC + 2.5))[:2] for x in xs_]
                halo_traco(cr, lambda: caminho(cr, pts), GOLD, 0.8 * h1, 6.5 * P.s)
            if h2 > 0.01:
                xs_ = np.linspace(XI0, XP0, 40)
                for sg in (1, -1):
                    pts = [P((x, 0.0, ZC + sg * float(z_def(x)) + 2.5))[:2] for x in xs_]
                    halo_traco(cr, lambda: caminho(cr, pts), GOLD, 0.8 * h2, 6.0 * P.s)

    # -------------------------------------------------------------- linhas de campo e |B| na face do ímã
    def pos_ima(self, cr, P, t):
        a_l = fx(t, 28.6, 29.0) * (1 - fx(t, 45.0, 45.7))
        if a_l <= 0.01: return
        xf = XI1 + 0.6
        self.campo.pinta(cr, P, xf, fx(t, 34.1, 35.0) * (1 - fx(t, 45.0, 45.7)))
        frac = fx(t, 28.6, 30.6)
        acende = 1 + 0.6 * janela(t, 32.4, 32.9, 33.6, 34.2)
        dim = 1 - 0.45 * fx(t, 37.0, 37.8)
        lw = (1.0 + 0.45 * P.s) * acende
        for ln in self.campo.linhas:
            n = max(2, int(len(ln) * frac))
            pts3 = np.column_stack([np.full(n, xf), ln[:n, 0], ln[:n, 1]])
            X, Y, _ = P(pts3)
            pts = list(zip(X, Y))
            if acende > 1.01: halo_traco(cr, lambda: caminho(cr, pts), BLUES[3], 0.8 * (acende - 1) / 0.6 * a_l, lw * 3)
            caminho(cr, pts); cr.set_line_cap(cairo.LINE_CAP_ROUND)
            cr.set_source_rgba(*BLUES[2], 0.85 * a_l * dim); cr.set_line_width(lw); cr.stroke()
            if frac > 0.95 and len(ln) > 20:                       # divisa no meio da linha: B para cima
                j = len(ln) // 2; (y0, z0), (y1, z1) = ln[j - 3], ln[j + 3]
                d = np.array([y1 - y0, z1 - z0]); d /= np.linalg.norm(d); nrm = np.array([-d[1], d[0]])
                c = np.array([y1, z1]); h = 4.0
                tri = [c + 1.2 * h * d, c - h * d + h * nrm, c - h * d - h * nrm]
                X, Y, _ = P(np.array([(xf, q[0], q[1]) for q in tri]))
                cr.move_to(X[0], Y[0]); cr.line_to(X[1], Y[1]); cr.line_to(X[2], Y[2]); cr.close_path()
                cr.set_source_rgba(*BLUES[1], 0.85 * a_l * dim * fx(frac, 0.95, 1.0)); cr.fill()
        # seta do gradiente (para cima), fora do vão
        ag = fx(t, 34.6, 35.3) * (1 - fx(t, 45.0, 45.7))
        if ag > 0.01:
            k = fx(t, 34.6, 35.6)
            (x0, y0, _), (x1, y1, _) = P((xf, -150.0, -50.0)), P((xf, -150.0, -50.0 + 95.0 * k))
            seta_brilho(cr, x0, y0, x1, y1, GOLD, ag, 5.0, 20)

    # -------------------------------------------------------------- o átomo-ímã no vão e as forças
    def forcas(self, cr, P, t):
        a = fx(t, 37.6, 38.1) * (1 - fx(t, 45.0, 45.6))
        if a <= 0.01: return
        xf = XI1 + 1.0; hl = 20.0
        al = math.pi * fx(t, 42.3, 44.7)
        u = np.array([math.sin(al), math.cos(al)])                # direção S → N no corte (y, z)
        pn, ps = np.array([0.0, ZC]) + hl * u, np.array([0.0, ZC]) - hl * u
        (xn, yn, _), (xs, ys, _), (xc, yc, _) = P((xf, *pn)), P((xf, *ps)), P((xf, 0.0, ZC))
        esc_ = 0.75 + 0.25 * smooth(fx(t, 37.6, 38.1))
        ima_barra(cr, xc + (xs - xc) * esc_, yc + (ys - yc) * esc_, xc + (xn - xc) * esc_, yc + (yn - yc) * esc_,
                  26.0 * P.s / 4.0, a, sombra=True)
        KF = 120.0
        bn = self.campo.at(*pn)[1] / self.campo.B0; bs = self.campo.at(*ps)[1] / self.campo.B0
        kn, ks, kr = fx(t, 38.8, 39.4), fx(t, 39.4, 40.0), fx(t, 40.4, 41.0)
        if kn > 0.01: seta_brilho(cr, xn, yn, xn, yn - KF * bn * kn, NAVY, a, 5.0, 18, 0.6)
        if ks > 0.01: seta_brilho(cr, xs, ys, xs, ys + KF * bs * ks, NAVY, a, 5.0, 18, 0.6)
        Lr = KF * (bn - bs) * kr
        if abs(Lr) > 3: seta_brilho(cr, xc + 150, yc, xc + 150, yc - Lr, GOLD, a, 7.0, 24)

    # -------------------------------------------------------------- marcas na placa (3D)
    def marcas(self, cr, P, t, dz):
        a_old = 1 - fx(t, 24.2, 25.2)
        if a_old > 0.01: fade_group(cr, a_old, lambda: super(Experimento, self).marcas(cr, P, 23.99, dz))
        ac = 1 - 0.8 * fx(t, 63.4, 64.2) - 0.2 * fx(t, 65.5, 66.3)
        rd = 2.3 * P.s
        if ac > 0.01:
            for i, ta in enumerate(self.tac):
                if t < ta: break
                X, Y, _ = P((XP0 - 0.5, self.yc[i], self.zl(self.yc[i], self.kc[i], self.cz[i])))
                cr.arc(X, Y, rd * smooth((t - ta) / 0.15), 0, 2 * math.pi); cr.set_source_rgba(*NAVY, 0.8 * ac); cr.fill()
        r = 13.0 * P.s
        for i, ta in enumerate(self.taq):
            if t < ta: break
            d = t - ta; si = int(self.sq[i])
            X, Y, _ = P((XP0 - 0.5, self.yq[i], self.zl(self.yq[i], self.kq[i], si)))
            ko = 1 - smooth(d / 0.22)
            if ko > 0.01 and t < 82.4:
                Xo, Yo, _ = P((XP0 - 0.5, self.yq[i], self.zl(self.yq[i], self.kq[i], -si)))
                nuvem(cr, Xo, Yo, r * (1 + 0.4 * (1 - ko)), 0.65 * ko, t, 1000 + i - 500 * si)
                nuvem(cr, X, Y, r * ko, 0.65 * ko, t, 1000 + i + 500 * si)
            if d < 0.35: brilho(cr, X, Y, 16 * P.s, BLUES[3], 0.7 * (1 - d / 0.35))
            cr.arc(X, Y, 2.5 * P.s * smooth(d / 0.15), 0, 2 * math.pi); cr.set_source_rgba(*NAVY, 0.85); cr.fill()
        # trajetórias clássicas em destaque
        for t0, mz in DESTAQUES_C:
            k = fx(t, t0, t0 + 1.0); a = k * (1 - fx(t, 59.2, 60.0))
            if a <= 0.01: continue
            xs_ = np.linspace(XC1, XO1 + (XP0 - XO1) * 1.0, 60)
            xs_ = xs_[xs_ <= XC1 + (XP0 - XC1) * k + 1]
            if len(xs_) < 2: continue
            pts = [P((x, 0.0, ZC + mz * float(z_def(x)) + 2.5))[:2] for x in xs_]
            traco_brilho(cr, lambda: caminho(cr, pts), GOLD, a, 3.0 * P.s, 0.8)

    # -------------------------------------------------------------- lupas
    def lupa_g(self, cr, P, p3, r1, C, R, a0, kr, dentro):
        p, q, _ = P(np.array(p3))
        if a0 > 0.01:
            cr.arc(p, q, r1, 0, 2 * math.pi); cr.set_source_rgba(*NAVY, a0); cr.set_line_width(3); cr.stroke()
        if kr <= 0.01: return
        cx, cy = C; r2 = R * (0.25 + 0.75 * kr)
        x2, y2 = p + (cx - p) * kr, q + (cy - q) * kr
        d = math.hypot(x2 - p, y2 - q)
        if d > r2 - r1 + 1:
            a = math.atan2(y2 - q, x2 - p); b = math.acos(max(-1.0, min(1.0, (r1 - r2) / d)))
            for s_ in (1, -1):
                u = a + s_ * b
                cr.move_to(p + r1 * math.cos(u), q + r1 * math.sin(u)); cr.line_to(x2 + r2 * math.cos(u), y2 + r2 * math.sin(u))
                cr.set_source_rgba(*NAVY, 0.22 * kr); cr.set_line_width(1.6); cr.stroke()
        cr.arc(x2 + 4, y2 + 6, r2, 0, 2 * math.pi); cr.set_source_rgba(*SHADOW, 0.22 * kr); cr.fill()
        cr.arc(x2, y2, r2, 0, 2 * math.pi); cr.set_source_rgba(1, 1, 1, 1); cr.fill()
        cr.save(); cr.arc(x2, y2, r2 - 2, 0, 2 * math.pi); cr.clip()
        dentro(cr, x2, y2, r2, kr)
        cr.restore()
        cr.arc(x2, y2, r2, 0, 2 * math.pi); cr.set_source_rgba(*NAVY, kr); cr.set_line_width(4); cr.stroke()

    def lupa(self, cr, P, t):
        # lupa da parte 1 (átomo-ímã) fechando
        k1 = 1 - fx(t, 24.0, 24.7)
        if k1 > 0.01:
            self.lupa_g(cr, P, self.LUPA_P, self.R1, self.CL, self.RL, 1 - fx(t, 24.5, 24.9), k1,
                        lambda cr_, x, y, r, kr: Aparato.dentro(self, cr_, Aparato.DUR - 0.01, x, y, r, kr))
        self.forcas(cr, P, t)
        # lupa da placa (partes 3 e 4)
        kp = fx(t, 49.6, 50.3) * (1 - fx(t, 81.0, 81.7))
        a0 = fx(t, 49.4, 49.8) * (1 - fx(t, 81.4, 81.8))
        if a0 > 0.01 or kp > 0.01:
            self.lupa_g(cr, P, (XP0, 0.0, ZC), 64.0, CL2, RL2, a0, kp, lambda cr_, x, y, r, kr: self.placa(cr_, t, x, y, r, kr))
        ax = janela(t, 63.8, 64.3, 65.5, 66.1)
        if ax > 0.01: errado(cr, CL2[0], CL2[1], ax, 1.5)

    def placa(self, cr, t, cx, cy, R, kr):
        cr.rectangle(cx - R, cy - R, 2 * R, 2 * R); cr.set_source_rgba(*mix(VIDRO, (1, 1, 1), 0.6), kr); cr.fill()
        M = M2
        def uv(y, z): return cx + M * y, cy - M * (z - ZC)
        # contorno da faixa clássica: sólido, depois tracejado (fantasma)
        a_cont = fx(t, 59.6, 60.4) * (1 - 0.45 * fx(t, 63.4, 64.2)) * (1 + 0.9 * janela(t, 80.2, 80.5, 80.7, 81.0)) * (1 - fx(t, 81.0, 81.5))
        if a_cont > 0.01:
            yy = np.linspace(-0.85 * W, 0.85 * W, 40)
            top = [uv(y, self.zl(y, 1.15, 1)) for y in yy]; bot = [uv(y, self.zl(y, 1.15, -1)) for y in yy[::-1]]
            caminho(cr, top + bot); cr.close_path()
            if t > 63.4: cr.set_dash([10, 8])
            cr.set_source_rgba(*NAVY, 0.7 * a_cont); cr.set_line_width(2.4); cr.stroke(); cr.set_dash([])
        # clássicos
        ac = 1 - 0.75 * fx(t, 63.4, 64.2) - 0.25 * fx(t, 65.5, 66.3)
        for i, ta in enumerate(self.tac):
            if t < ta - 0.3: break
            u, v = uv(self.yc[i], self.zl(self.yc[i], self.kc[i], self.cz[i]))
            d = t - ta
            kd = smooth((d - 0.8) / 0.25)
            if kd > 0.01 and ac > 0.01:
                cr.arc(u, v, 3.4 * kd, 0, 2 * math.pi); cr.set_source_rgba(*NAVY, 0.8 * kr * ac); cr.fill()
            kb = smooth((d + 0.3) / 0.3) * (1 - kd)
            if kb > 0.01:
                my, mz = self.mu[i][1], self.mu[i][2]; L = 13.0 * max(0.3, math.hypot(my, mz)) * kb
                ang = math.atan2(mz, my)
                ima_barra(cr, u - L * math.cos(ang), v + L * math.sin(ang), u + L * math.cos(ang), v - L * math.sin(ang), 8.0 * kb, kr)
        for t0, mz in DESTAQUES_C:
            k = fx(t, t0 + 0.7, t0 + 1.0); a = k * (1 - fx(t, 59.2, 60.0))
            if a <= 0.01: continue
            u, v = uv(0.0, self.zl(0.0, 1.0, mz)); my = math.sqrt(max(0.0, 1 - mz * mz)); L = 17.0
            ang = math.atan2(mz, my)
            ima_barra(cr, u - L * math.cos(ang), v + L * math.sin(ang), u + L * math.cos(ang), v - L * math.sin(ang), 11.0, kr * a,
                      glow_n=0.9 * a, glow_s=0.9 * a)
        # quânticos
        for i, ta in enumerate(self.taq):
            kd = smooth((t - ta - (1.1 if self.evq[i] else 0.0)) / 0.35)
            if i in self.dest: kd = smooth((t - max(ta + 1.1, 81.0)) / 0.35)
            if kd > 0.01:
                u, v = uv(self.yq[i], self.zl(self.yq[i], self.kq[i], int(self.sq[i])))
                cr.arc(u, v, 3.6 * kd, 0, 2 * math.pi); cr.set_source_rgba(*NAVY, 0.85 * kr); cr.fill()
        for i, ta in enumerate(self.taq):
            dest = i in self.dest
            fim = (max(ta + 1.1, 81.0) if dest else ta + 1.1)
            if t < ta - 0.45 or t > fim + 0.4 or not self.evq[i]: continue
            si = int(self.sq[i]); u = cx + M * self.yq[i]
            def v(sg): return uv(0, self.zl(self.yq[i], self.kq[i], sg))[1]
            if t < ta:
                k = smooth((t - (ta - 0.45)) / 0.45)
                for sg in (1, -1): nuvem(cr, u, v(sg), 20, 0.8 * k * kr, t, 2000 + i + 500 * sg)
                continue
            d = t - ta
            ko = 1 - smooth(d / 0.25)
            if ko > 0.01: nuvem(cr, u, v(-si), 20 * (1 + 0.4 * (1 - ko)), 0.8 * ko * kr, t, 2000 + i - 500 * si)
            kc = smooth(d / 0.3)
            if kc < 0.99: nuvem(cr, u, v(si), 20 * (1 - 0.7 * kc), 0.8 * (1 - kc) * kr, t, 2000 + i + 500 * si)
            if d < 0.4: brilho(cr, u, v(si), 30, BLUES[3], 0.6 * (1 - d / 0.4) * kr)
            km = kc * (1 - smooth((t - fim) / 0.35))
            g = 1.0 * janela(t, ta + 0.1, ta + 0.4, fim - 0.6, fim) if dest else 0.0
            L, w, vv = (26 + 10 * g) * km, (9 + 3 * g) * km, v(si)
            if L > 1: ima_barra(cr, u, vv + si * L / 2, u, vv - si * L / 2, w, kr, glow_n=g, glow_s=g)
        # direção do campo (B para cima)
        ab = janela(t, 75.4, 76.0, 80.6, 81.0) * kr
        if ab > 0.01: seta_brilho(cr, cx - 165, cy + 55, cx - 165, cy - 55, TEAL, ab, 5.0, 20, 0.6)


FATIAS = {"sg_campo": (24.0, 21.0), "sg_classico": (45.0, 20.5), "sg_observado": (65.5, 21.5), "completo": (24.0, 63.0)}


class Fatia:
    def __init__(self, cena, ini, dur): self.c, self.INI, self.DUR = cena, ini, dur

    def draw(self, cr, t): self.c.draw(cr, t + self.INI)


if __name__ == "__main__":
    modo, out = sys.argv[1], sys.argv[2]
    st = [float(s) for s in sys.argv[4].split(",")] if len(sys.argv) > 4 and sys.argv[3] == "--frames" else None
    ini, dur = FATIAS[modo]
    if st is not None: st = [s - ini for s in st]                  # --frames em tempo GLOBAL
    render(Fatia(Experimento(), ini, dur), out, st)
