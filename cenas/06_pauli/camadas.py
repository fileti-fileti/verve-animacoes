"""Vídeo 09 (Pauli): as órbitas saem do plano e o átomo ganha camadas 3D. Carbono de Bohr. Sem texto. Fundo branco.

Modo:
    camadas  (25 s) Carbono em anéis coplanares (Bohr 1913: 2 elétrons no anel interno, 4 no externo), visto de
             frente; a câmera baixa até ver o átomo de lado (tudo vira uma linha) e volta. O anel externo se abre em
             4 elipses de mesmo a (n = 2, k = 1, b/a = 1/2, núcleo no foco). Os planos das órbitas saem do plano
             comum: as 4 elipses apontam para os vértices de um tetraedro e os 2 círculos internos ficam em planos a
             120° (carbono de Bohr, 1922), com a câmera girando. Por fim, duas cascas esféricas translúcidas.

Física (semiquantitativa): mesmo a -> mesmo período no anel/elipses externos (Kepler, anomalia média comum);
T_interno = T_externo·(R1/a2)^1,5. Escala comprimida: a2/R1 = 2,26 (no modelo, ~7, pelo Z efetivo). As elipses
2₁ penetram o anel interno (como no modelo de Bohr). Núcleo fora de escala, como em toda a série.
Projeção ortográfica feita à mão: azimute psi em torno do eixo vertical, elevação phi (numeros.proj).
Uso:
    .venv/bin/python cenas/06_pauli/camadas.py camadas renders/06_pauli/pauli_20_camadas.mp4
    .venv/bin/python cenas/06_pauli/camadas.py camadas previews/pc20 --frames 3,9,15,22
"""
import sys, os, math
AQUI = os.path.dirname(os.path.abspath(__file__))
for p in ("04_bohr", "05_sommerfeld", "06_pauli"): sys.path.insert(0, os.path.join(AQUI, "..", p))
import numpy as np
import cairo
from estilo import *
from bohr import pulso, fade_group
from numeros import proj

C1, C2 = COR_NIVEL[1], COR_NIVEL[2]


def nrm(v): v = np.asarray(v, float); return v / np.linalg.norm(v)


def quat(Rm):
    """Matriz de rotação -> quatérnio (w, x, y, z)."""
    tr = np.trace(Rm)
    if tr > 0:
        s = 2 * math.sqrt(tr + 1); return np.array([0.25 * s, (Rm[2, 1] - Rm[1, 2]) / s, (Rm[0, 2] - Rm[2, 0]) / s, (Rm[1, 0] - Rm[0, 1]) / s])
    i = int(np.argmax(np.diag(Rm)))
    j, k = (i + 1) % 3, (i + 2) % 3
    s = 2 * math.sqrt(1 + Rm[i, i] - Rm[j, j] - Rm[k, k])
    q = np.zeros(4); q[0] = (Rm[k, j] - Rm[j, k]) / s; q[1 + i] = 0.25 * s
    q[1 + j] = (Rm[j, i] + Rm[i, j]) / s; q[1 + k] = (Rm[k, i] + Rm[i, k]) / s
    return q


def rotq(q):
    w, x, y, z = q
    return np.array([[1 - 2 * (y * y + z * z), 2 * (x * y - w * z), 2 * (x * z + w * y)],
                     [2 * (x * y + w * z), 1 - 2 * (x * x + z * z), 2 * (y * z - w * x)],
                     [2 * (x * z - w * y), 2 * (y * z + w * x), 1 - 2 * (x * x + y * y)]])


def slerp_id(q, k):
    """Da identidade até q, fração k."""
    if q[0] < 0: q = -q
    ang = 2 * math.acos(min(1.0, q[0])); s = math.sqrt(max(1e-12, 1 - q[0] ** 2))
    if ang < 1e-6: return np.eye(3)
    ax = q[1:] / s; h = 0.5 * ang * k
    return rotq(np.array([math.cos(h), *(math.sin(h) * ax)]))


def kepler_E(M, e):
    E = np.array(M, float)
    for _ in range(12): E = E - (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
    return E


class Orbita:
    """Elipse (ou círculo) com o núcleo no foco: U aponta para o afélio, V é o eixo menor (sentido do movimento)."""
    def __init__(self, a, U0, V0, U1, V1, col, M0):
        self.a, self.col, self.M0 = a, col, M0
        F0 = np.column_stack([U0, V0, np.cross(U0, V0)]); F1 = np.column_stack([U1, V1, np.cross(U1, V1)])
        self.F0 = F0; self.q = quat(F1 @ F0.T)

    def frame(self, k):
        return slerp_id(self.q, k) @ self.F0

    def pontos(self, e, F, M):
        E = kepler_E(M, e); b = self.a * math.sqrt(1 - e * e)
        x = -self.a * (np.cos(E) - e); y = -b * np.sin(E)          # afélio em +U
        return np.outer(x, F[:, 0]) + np.outer(y, F[:, 1])


class Camadas:
    DUR = 25.0
    CX, CY = 960.0, 540.0
    R1, A2 = 95.0, 215.0
    B2 = 0.5                                                   # b/a final (n = 2, k = 1)
    T2 = 5.0
    # fases
    T_DESCE, D_DESCE = 1.5, 2.8                                # câmera: de frente -> de lado
    T_SOBE, D_SOBE = 5.0, 2.0                                  # e de volta
    T_ELI, D_ELI = 7.2, 2.6                                    # anel externo -> 4 elipses
    T_TILT, D_TILT, STAG = 10.5, 3.6, 0.45                     # planos saem do plano comum
    T_CAM, D_CAM = 10.5, 4.5                                   # câmera de frente -> elevada 22°
    PHI_F = math.radians(22)
    T_ROT = 11.0; W_ROT = math.radians(14)                     # giro do azimute (°/s)
    T_CASCA, D_CASCA = 17.0, 2.0

    def __init__(self):
        self.T1 = self.T2 * (self.R1 / self.A2) ** 1.5
        up = np.array([0.0, 1.0, 0.0])
        # externo: plano comum horizontal (x-z), afélios em 0/90/180/270°; alvo: vértices de um tetraedro
        tet = [up] + [np.array([math.sqrt(8 / 9) * math.cos(th), -1 / 3, math.sqrt(8 / 9) * math.sin(th)])
                      for th in np.radians([90, 210, 330])]
        self.ext = []
        for i in range(4):
            al = i * math.pi / 2
            U0 = np.array([math.cos(al), 0.0, math.sin(al)]); V0 = np.array([-math.sin(al), 0.0, math.cos(al)])
            U1 = nrm(tet[i])
            if i == 0: V1 = nrm(np.array([1.0, 0.0, 0.6]))
            else:
                hz = nrm(np.cross(up, U1)); vt = nrm(up - (up @ U1) * U1)
                V1 = nrm(0.6 * hz + 0.8 * vt * (1 if i % 2 else -1))
            V1 = nrm(V1 - (V1 @ U1) * U1)
            if V1 @ V0 < 0 and i: V1 = -V1
            self.ext.append(Orbita(self.A2, U0, V0, U1, V1, C2, 0.0))
        # interno: um anel, 2 elétrons opostos; alvo: dois planos a 120° (normais a ±60° da vertical)
        self.int = []
        for s, ph in ((1, 0.0), (-1, math.pi)):
            U0 = np.array([1.0, 0.0, 0.0]); V0 = np.array([0.0, 0.0, 1.0])
            ang = math.radians(60) * s
            V1 = np.array([0.0, math.sin(ang), math.cos(ang)])
            self.int.append(Orbita(self.R1, U0, V0, U0, V1, C1, ph))

    # ---------------------------------------------------------------- câmera
    def cam(self, t):
        k1 = smooth((t - self.T_DESCE) / self.D_DESCE); k2 = smooth((t - self.T_SOBE) / self.D_SOBE)
        phi = math.pi / 2 * (1 - k1 + k2)
        k3 = smooth((t - self.T_CAM) / self.D_CAM)
        phi = phi + (self.PHI_F - math.pi / 2) * k3
        # azimute: aceleração constante por 1 s, depois W_ROT constante
        tr = t - self.T_ROT
        psi = 0.0 if tr <= 0 else self.W_ROT * tr * tr / 2 if tr < 1 else self.W_ROT * (tr - 0.5)
        return phi, psi

    def tela(self, P, phi, psi):
        c, s = math.cos(psi), math.sin(psi)
        x = P[:, 0] * c + P[:, 2] * s; z = -P[:, 0] * s + P[:, 2] * c; y = P[:, 1]
        X = self._cx + x; Y = self.CY - (y * math.cos(phi) - z * math.sin(phi)); D = y * math.sin(phi) + z * math.cos(phi)
        return X, Y, D

    _cx = CX

    # ---------------------------------------------------------------- desenho
    def draw(self, cr, t):
        a0 = smooth(t / 0.8)
        fade_group(cr, a0, lambda: self._draw(cr, t))

    def cascas(self, cr, kc, kd=0.0):
        """Cascas translúcidas; kd -> 1: o preenchimento some e a borda vira tracejada (não é parede)."""
        cx, cy = self._cx, self.CY
        for R, col, amax in ((self.R_EXT, C2, 0.16), (self.R_INT, C1, 0.20)):
            ka = kc * (1 - kd)
            if ka > 0.01:
                g = cairo.RadialGradient(cx, cy, 0, cx, cy, R)
                g.add_color_stop_rgba(0.0, *col, 0.0); g.add_color_stop_rgba(0.72, *col, 0.25 * amax * ka)
                g.add_color_stop_rgba(0.96, *col, 0.75 * amax * ka); g.add_color_stop_rgba(1.0, *col, 0.0)
                cr.set_source(g); cr.arc(cx, cy, R, 0, 2 * math.pi); cr.fill()
                traco_brilho(cr, lambda R=R: cr.arc(cx, cy, R - 2, 0, 2 * math.pi), col, 0.30 * ka, 1.6, 0.6)
            if kd > 0.01:
                cr.save(); cr.set_dash([7, 9])
                traco_brilho(cr, lambda R=R: cr.arc(cx, cy, R - 2, 0, 2 * math.pi), col, 0.55 * kd * kc, 2.0, 0.0)
                cr.restore()

    def _draw(self, cr, t, cam=None, kc=None, kd=0.0, fantasmas=0.0, g_extra=0.0):
        phi, psi = cam if cam else self.cam(t)
        ke = smooth((t - self.T_ELI) / self.D_ELI)
        e2 = math.sqrt(1 - (1 - (1 - self.B2) * ke) ** 2)
        g_eli = pulso(t, self.T_ELI + self.D_ELI + 0.2, 0.2, 1.2)
        if kc is None: kc = smooth((t - self.T_CASCA) / self.D_CASCA)
        self.cascas(cr, kc, kd)
        if fantasmas > 0.01: self.desenha_fantasmas(cr, phi, psi, fantasmas)
        orbs = []   # (orbita, e, frame, M atual, período, glow do traço)
        for i, o in enumerate(self.ext):
            kt = smooth((t - self.T_TILT - self.STAG * i) / self.D_TILT)
            g = (0.25 + 0.75 * ke) * (1 - kt) + kt
            orbs.append((o, e2, o.frame(kt), 2 * math.pi * t / self.T2 + o.M0, self.T2, g * (1 + 2.0 * g_eli + 2.0 * pulso(t, self.T_TILT + self.STAG * i + self.D_TILT, 0.2, 1.0) + g_extra)))
        for i, o in enumerate(self.int):
            kt = smooth((t - self.T_TILT - 0.9 - self.STAG * i) / self.D_TILT)
            orbs.append((o, 0.0, o.frame(kt), 2 * math.pi * t / self.T1 + o.M0, self.T1, (0.5 + 0.5 * kt) * (1 + g_extra)))
        Ms = np.linspace(0, 2 * math.pi, 241)
        tracos, eletrons = [], []
        for o, e, F, M, T, g in orbs:
            X, Y, D = self.tela(o.pontos(e, F, Ms), phi, psi)
            tracos.append((X, Y, D, o.col, g))
            Mr = M - 2 * math.pi * np.linspace(0.24, 0.0, 16) / T
            Xe, Ye, De = self.tela(o.pontos(e, F, Mr), phi, psi)
            eletrons.append((list(zip(Xe, Ye)), De[-1]))
        desenha_atomo(cr, tracos, eletrons, self._cx, self.CY)

    def desenha_fantasmas(self, cr, phi, psi, a):
        """Órbitas de mesma energia (mesmo a) em várias orientações: o envelope delas é a casca."""
        Ms = np.linspace(0, 2 * math.pi, 121)
        for o, e, F in self.fant:
            X, Y, D = self.tela(o.pontos(e, F, Ms), phi, psi)
            cr.new_path(); cr.move_to(X[0], Y[0])
            for x, y in zip(X[1:], Y[1:]): cr.line_to(x, y)
            cr.set_source_rgba(*o.col, 0.22 * a); cr.set_line_width(1.5); cr.stroke()


Camadas.R_EXT = Camadas.A2 * (1 + math.sqrt(1 - Camadas.B2 ** 2)) + 14
Camadas.R_INT = Camadas.R1 + 14


def metade(X, Y, D, frente):
    segs, cur = [], []
    for x, y, d in zip(X, Y, D):
        if (d >= -1e-6) == frente: cur.append((x, y))
        elif cur: segs.append(cur); cur = []
    if cur: segs.append(cur)
    if len(segs) > 1 and (D[0] >= -1e-6) == frente and (D[-1] >= -1e-6) == frente: segs = [segs[-1] + segs[0]] + segs[1:-1]
    return segs


def desenha_atomo(cr, tracos, eletrons, cx, cy):
    """Metades de trás (40%), elétrons de trás, núcleo, metades da frente, elétrons da frente."""
    def tr(segs):
        for s in segs:
            cr.move_to(*s[0])
            for q in s[1:]: cr.line_to(*q)
    for X, Y, D, col, g in tracos: traco_brilho(cr, lambda: tr(metade(X, Y, D, False)), col, 0.40, 3.5, 0.5 * g)
    for pts, d in eletrons:
        if d < -1e-6: rastro_curvo(cr, pts, 0.75, 1.0); electron(cr, *pts[-1], 0.75, 1.0)
    ion(cr, cx, cy, R_ION)
    for X, Y, D, col, g in tracos: traco_brilho(cr, lambda: tr(metade(X, Y, D, True)), col, 0.95, 4.0, g)
    for pts, d in eletrons:
        if d >= -1e-6: rastro_curvo(cr, pts, 1.0, 1.0); electron(cr, *pts[-1], 1.0, 1.0)


class CamadasNiveis(Camadas):
    """p21 (25 s), emenda no último quadro da p20 (t20 = 25 + t). Parte 1: o átomo de camadas vai para a direita
    (escala 0,8) e, à esquerda, surge o átomo de 1913 como disco plano (anéis coplanares + disco translúcido),
    com a mesma câmera; a câmera baixa até 3° e volta: o disco vira uma linha, as cascas seguem redondas.
    Parte 2: o disco sai, o átomo vai para a esquerda; as cascas perdem o preenchimento e a borda vira
    tracejada (não é parede); órbitas fantasmas de mesma energia preenchem cada casca; pontilhados ligam cada
    casca a um nível de energia à direita, com os elétrons (2 e 4) no nível."""
    DUR = 25.0
    T20 = 25.0
    S = 0.8
    X_DIR, X_ESQ, X_P2 = 1400.0, 520.0, 600.0
    T_SAI, D_SAI = 1.0, 2.0
    T_DISCO, D_DISCO = 2.5, 1.5
    T_MERG, D_MERG = 4.5, 5.0; PHI_MIN = math.radians(3)
    T_FIM1, D_FIM1 = 11.0, 2.0
    T_TRAC, D_TRAC = 13.0, 1.8
    T_FANT, D_FANT = 15.0, 2.5
    T_NIV = 18.5
    XN0, XN1 = 1180.0, 1620.0
    YN = {1: 830.0, 2: 360.0}

    def __init__(self):
        super().__init__()
        rng = np.random.default_rng(7)
        self.fant = []
        def ori():
            U = nrm(rng.normal(size=3)); V = nrm(np.cross(U, rng.normal(size=3))); return np.column_stack([U, V, np.cross(U, V)])
        for k in range(14):                                     # n = 2: elipses k = 1 e círculos k = 2, mesmo a
            o = self.ext[0]; e = math.sqrt(1 - self.B2 ** 2) if k % 3 else 0.0
            self.fant.append((o, e, ori()))
        for k in range(7):
            self.fant.append((self.int[0], 0.0, ori()))

    def camera(self, t):
        phi, psi = Camadas.cam(self, self.T20 + t)
        u = (t - self.T_MERG) / self.D_MERG
        if 0 < u < 1: phi = self.PHI_F + (self.PHI_MIN - self.PHI_F) * math.sin(math.pi * smooth(u))
        return phi, psi

    def disco(self, cr, t, phi, psi):
        """Átomo de 1913: anéis coplanares (2 + 4 elétrons) e um disco translúcido, plano horizontal."""
        us = np.linspace(0, 2 * math.pi, 241)
        def anel(R):
            return np.column_stack([R * np.cos(us), 0 * us, R * np.sin(us)])
        P = anel(self.A2 + 40); X, Y, D = self.tela(P, phi, psi)
        cr.new_path(); cr.move_to(X[0], Y[0])
        for x, y in zip(X[1:], Y[1:]): cr.line_to(x, y)
        cr.close_path(); cr.set_source_rgba(*C2, 0.07); cr.fill_preserve()
        cr.set_source_rgba(*C2, 0.30); cr.set_line_width(1.6); cr.stroke()
        tracos, eletrons = [], []
        for R, T, n, col, g in ((self.A2, self.T2, 4, C2, 1.0), (self.R1, self.T1, 2, C1, 0.5)):
            X, Y, D = self.tela(anel(R), phi, psi); tracos.append((X, Y, D, col, g))
            for i in range(n):
                th0 = 2 * math.pi * (self.T20 + t) / T + 2 * math.pi * i / n
                th = th0 - 2 * math.pi * np.linspace(0.24, 0.0, 16) / T
                Pe = np.column_stack([R * np.cos(th), 0 * th, R * np.sin(th)])
                Xe, Ye, De = self.tela(Pe, phi, psi); eletrons.append((list(zip(Xe, Ye)), De[-1]))
        desenha_atomo(cr, tracos, eletrons, self._cx, self.CY)

    def escalado(self, cr, cx, s, fn):
        cr.save(); cr.translate(cx, self.CY); cr.scale(s, s); cr.translate(-self.CX, -self.CY)
        self._cx = self.CX; fn(); cr.restore()

    def draw(self, cr, t):
        cam = self.camera(t)
        k1 = smooth((t - self.T_SAI) / self.D_SAI); k2 = smooth((t - self.T_FIM1) / self.D_FIM1)
        cx = self.CX + (self.X_DIR - self.CX) * k1 + (self.X_P2 - self.X_DIR) * k2
        s = 1 + (self.S - 1) * k1
        kd = smooth((t - self.T_TRAC) / self.D_TRAC); kf = smooth((t - self.T_FANT) / self.D_FANT)
        kn = smooth((t - self.T_NIV) / 1.2)
        gx = 1.5 * pulso(t, self.T_FANT + self.D_FANT + 0.3, 0.2, 1.2)
        # disco de 1913 (parte 1)
        ad = smooth((t - self.T_DISCO) / self.D_DISCO) * (1 - smooth((t - self.T_FIM1) / 1.2))
        if ad > 0.01:
            fade_group(cr, ad, lambda: self.escalado(cr, self.X_ESQ, self.S, lambda: self.disco(cr, t, *cam)))
        self.escalado(cr, cx, s, lambda: self._draw(cr, self.T20 + t, cam=cam, kc=1.0, kd=kd, fantasmas=kf, g_extra=gx))
        self._cx = self.CX
        # níveis de energia (parte 2)
        if kn > 0.01:
            for n, R in ((1, self.R_INT), (2, self.R_EXT)):
                kk = smooth((t - self.T_NIV - 0.6 * (n - 1)) / 1.2)
                if kk <= 0.01: continue
                y = self.YN[n]; xa = cx + s * R * 0.70; ya = self.CY - s * R * 0.70 * (1 if n == 2 else -1)
                dashed_line(cr, [(xa, ya), (xa + (self.XN0 - 12 - xa) * kk, ya + (y - ya) * kk)], COR_NIVEL[n], 0.55, 1.6, (3, 7))
                nivel(cr, self.XN0, self.XN1, y, COR_NIVEL[n], 0.95, 5.0, 1.0 + 1.5 * pulso(t, self.T_NIV + 0.6 * (n - 1) + 1.4, 0.2, 1.0), frac=kk)
                ne = 2 if n == 1 else 4
                for i in range(ne):
                    ae = smooth((t - self.T_NIV - 0.6 * (n - 1) - 1.2 - 0.25 * i) / 0.5)
                    xe = (self.XN0 + self.XN1) / 2 + (i - (ne - 1) / 2) * 56
                    if ae > 0.01: electron(cr, xe, y - 22, ae, 0.6 + 0.4 * ae)


MODOS = {"camadas": Camadas, "camadas_niveis": CamadasNiveis}

if __name__ == "__main__":
    modo, out = sys.argv[1], sys.argv[2]
    st = [float(s) for s in sys.argv[4].split(",")] if len(sys.argv) > 4 and sys.argv[3] == "--frames" else None
    render(MODOS[modo](), out, st)
