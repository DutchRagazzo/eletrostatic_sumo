# -*- coding: utf-8 -*-
"""
bloco2_simetria_cilindrica.py
=============================
Bloco 2 — Simetria cilíndrica e Lei de Gauss em cabos.

Experimentos:
  2A  Perfis radiais V(r) e E(r)
  2B  Capacitância parasita e corrente de modo comum
  2C  Otimização da razão b/a
"""

import numpy as np
import dados_experimento as dados
import fisica
import graficos


def experimento_2A():
    """Perfis radiais do cabo de potência."""
    print("\n=== Experimento 2A — Perfis V(r) e E(r) ===")
    a = dados.RAIO_CONDUTOR_EQ
    b = dados.RAIO_ISOLANTE_B_CENARIO
    V0 = dados.V_BAT_MAX
    eps_r = dados.EPS_R_ISOLANTE_CENARIO

    r = np.linspace(a, b, 1001)
    V = fisica.potencial_coaxial(r, a, b, V0)
    E = fisica.campo_coaxial(r, a, b, V0, eps_r)

    # Verificação da integral ∫ E dr = V0
    integral = np.trapezoid(E, r)
    print(f"a = {a*1e3:.3f} mm, b = {b*1e3:.3f} mm (b/a = {b/a:.3f}), V0 = {V0} V")
    print(f"E_max (em r=a) = {E[0]:.3e} V/m")
    print(f"Verificação ∫E dr ≈ {integral:.3f} V (deve ≈ {V0})")

    caminho = graficos.plot_perfis_cabo(r, V, E, a, b)
    return {"E_max": E[0], "integral": integral, "grafico": caminho}


def experimento_2B():
    """Sensibilidade da capacitância e corrente; não são medições do cabo real."""
    print("\n=== Experimento 2B — Sensibilidade RC e corrente capacitiva ===")
    a = dados.RAIO_CONDUTOR_EQ
    b = dados.RAIO_ISOLANTE_B_CENARIO
    eps_r = dados.EPS_R_ISOLANTE_CENARIO
    L = dados.COMPRIMENTO_CABO_CENARIO
    C_linha = fisica.capacitancia_por_metro(a, b, eps_r)
    C_total = C_linha * L
    print(f"Modelo cilíndrico ideal: a={a*1e3:.3f} mm; b={b*1e3:.3f} mm (b é hipótese)")
    print(f"C'={C_linha*1e12:.2f} pF/m; C para L={L:.2f} m: {C_total*1e12:.2f} pF")
    print("Nota: b = 1,35 mm é aproximação adotada pela equipe (capa isolante, dados de compra e régua); εr = 3 é hipótese [D].")
    cenarios=[]
    for dvdt in dados.DV_DT_CENARIOS:
        Ic=C_total*dvdt
        for R in dados.R_FONTE_CENARIOS:
            tau=R*C_total
            cenarios.append({"dVdt":dvdt,"R":R,"Ic":Ic,"tau":tau})
            print(f"dV/dt={dvdt:.1e} V/s; Rfonte={R:g} Ω -> Ic={Ic*1e6:.3g} µA; τ={tau*1e9:.3g} ns")
    print("ATENÇÃO: L, b, εr, dV/dt e R são hipóteses de sensibilidade; não medidos.")
    return {"C_linha":C_linha,"C_total":C_total,"cenarios":cenarios}

def experimento_2C():
    """Otimização da razão b/a."""
    print("\n=== Experimento 2C — Otimização b/a ===")
    b_fixo = dados.RAIO_ISOLANTE_B_CENARIO
    V0 = dados.V_BAT_MAX
    eps_r = dados.EPS_R_ISOLANTE_CENARIO

    razoes, E_max, razao_ot, E_ot = fisica.otimizar_razao_ba(b_fixo, V0, eps_r)
    print(f"Razão ótima teórica b/a = e ≈ {np.e:.4f}")
    print(f"E_max mínimo = {E_ot:.3e} V/m")

    caminho = graficos.plot_otimizacao_ba(razoes, E_max, razao_ot)
    return {"razao_otima": razao_ot, "E_min": E_ot, "grafico": caminho}


def run_bloco2():
    """Executa todos os experimentos do Bloco 2."""
    print("\n" + "=" * 60)
    print("BLOCO 2 — Simetria cilíndrica (cabos)")
    print("=" * 60)
    r = {}
    r["2A"] = experimento_2A()
    r["2B"] = experimento_2B()
    r["2C"] = experimento_2C()
    return r
