# -*- coding: utf-8 -*-
"""
fisica.py
=========
Modelos físicos analíticos de eletrostática usados no projeto.

Contém as equações fechadas (soluções analíticas) de:
  - Isolamento planar com dielétricos em série
  - Cabo coaxial / simetria cilíndrica (Lei de Gauss)
  - Energia eletrostática e transiente RC
  - Efeito ponta e ESD
"""

import numpy as np
from dados_experimento import EPS0, E_RUP_AR


# ---------------------------------------------------------------------------
# BLOCO 1 — Isolamento planar (dielétricos em série)
# ---------------------------------------------------------------------------
def campo_dieletricos_serie(V0, d1, eps_r1, d2, eps_r2):
    """
    Campo elétrico em dois dielétricos planos em série.

    Continuidade de Dn ⇒ ε1 E1 = ε2 E2.
    Retorna (E1, E2) em V/m.
    """
    E1 = V0 / (d1 + d2 * (eps_r1 / eps_r2))
    E2 = E1 * (eps_r1 / eps_r2)
    return E1, E2


def potencial_perfil_planar(V0, d1, eps_r1, d2, eps_r2, n=200):
    """
    Perfil V(x) e E(x) ao longo da espessura total d1+d2.
    Meio 1 (ar) ocupa 0 ≤ x ≤ d1; meio 2 (verniz) ocupa d1 ≤ x ≤ d1+d2.
    """
    E1, E2 = campo_dieletricos_serie(V0, d1, eps_r1, d2, eps_r2)
    x = np.linspace(0, d1 + d2, n)
    V = np.zeros_like(x)
    E = np.zeros_like(x)
    for i, xi in enumerate(x):
        if xi <= d1:
            E[i] = E1
            V[i] = V0 - E1 * xi
        else:
            E[i] = E2
            V[i] = V0 - E1 * d1 - E2 * (xi - d1)
    return x, V, E, E1, E2


# ---------------------------------------------------------------------------
# BLOCO 2 — Simetria cilíndrica (Lei de Gauss)
# ---------------------------------------------------------------------------
def campo_coaxial(r, a, b, V0, eps_r):
    """
    Campo elétrico radial E(r) em cabo coaxial ideal (a < r < b).
    E(r) = V0 / (r * ln(b/a))
    """
    return V0 / (r * np.log(b / a))


def potencial_coaxial(r, a, b, V0):
    """
    Potencial V(r) com referência V(b) = 0.
    V(r) = V0 * ln(b/r) / ln(b/a)
    """
    return V0 * np.log(b / r) / np.log(b / a)


def capacitancia_por_metro(a, b, eps_r):
    """
    Capacitância por unidade de comprimento C' = 2π ε0 εr / ln(b/a)  [F/m]
    """
    return 2 * np.pi * EPS0 * eps_r / np.log(b / a)


def otimizar_razao_ba(b_fixo, V0, eps_r, n=200):
    """
    Demonstra que E(a) é minimizado quando b/a = e ≈ 2.718.
    Mantém b fixo e varia a.
    """
    razoes = np.linspace(1.2, 6.0, n)
    E_max = np.zeros_like(razoes)
    for i, ratio in enumerate(razoes):
        a = b_fixo / ratio
        E_max[i] = V0 / (a * np.log(ratio))
    idx_min = np.argmin(E_max)
    return razoes, E_max, razoes[idx_min], E_max[idx_min]


# ---------------------------------------------------------------------------
# BLOCO 3 — Energia eletrostática e transiente RC
# ---------------------------------------------------------------------------
def energia_capacitor(C, V):
    """Ue = (1/2) C V²  [J]"""
    return 0.5 * C * V**2


def carga_capacitor(C, V):
    """Q = C V  [C]"""
    return C * V


def transiente_rc(C, R, Vfonte, t):
    """
    VC(t) = Vfonte (1 - exp(-t/τ)),  I(t) = (Vfonte/R) exp(-t/τ)
    τ = R C
    """
    tau = R * C
    VC = Vfonte * (1.0 - np.exp(-t / tau))
    I = (Vfonte / R) * np.exp(-t / tau)
    return VC, I, tau


def resistor_sangria(C, V0, V_alvo, t_alvo):
    """
    Dimensiona R_bleeder para que V(t_alvo) = V_alvo.
    V(t) = V0 exp(-t/(R C))  ⇒  R = -t / (C ln(V_alvo/V0))
    """
    if V_alvo >= V0:
        return None  # já está abaixo do alvo
    return -t_alvo / (C * np.log(V_alvo / V0))


# ---------------------------------------------------------------------------
# BLOCO 4 — Efeito ponta e ESD
# ---------------------------------------------------------------------------
def capacitancia_esferica(Req):
    """C ≈ 4π ε0 Req  [F]  (condutor esférico isolado)"""
    return 4 * np.pi * EPS0 * Req


def campo_esferico(r, Q):
    """E(r) = Q / (4π ε0 r²)  para r ≥ Req"""
    return Q / (4 * np.pi * EPS0 * r**2)


def fator_amplificacao_ponta(Req, rponta):
    """Eponta / Ecorpo ≈ Req / rponta"""
    return Req / rponta


def distancia_arco(V, E_rup=E_RUP_AR):
    """Estimativa grosseira darco ≈ V / Erup  [m]"""
    return V / E_rup


def energia_esd(C, V):
    """UESD = (1/2) C V²  [J]"""
    return 0.5 * C * V**2
