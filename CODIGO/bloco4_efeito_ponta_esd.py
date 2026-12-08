# -*- coding: utf-8 -*-
"""
bloco4_efeito_ponta_esd.py
==========================
Bloco 4 — Equilíbrio eletrostático, efeito ponta e ESD.

Experimentos:
  4A  Mapeamento do efeito ponta
  4B  Limiar de descarga disruptiva e energia de pulso
"""

import numpy as np
import dados_experimento as dados
import fisica
import graficos


def experimento_4A():
    """Fator de amplificação e perfis radiais."""
    print("\n=== Experimento 4A — Efeito ponta ===")
    Req = dados.R_EQ_CHASSI_CENARIO
    rp = dados.R_PONTA_CENARIO
    fator = fisica.fator_amplificacao_ponta(Req, rp)

    # Potencial hipotético de referência para o gráfico
    V_ref = 1000.0
    C = fisica.capacitancia_esferica(Req)
    Q = C * V_ref

    r = np.linspace(Req, 5 * Req, 300)
    V = Q / (4 * np.pi * dados.EPS0 * r)
    E = fisica.campo_esferico(r, Q)

    print(f"Req (corpo) = {Req*100:.1f} cm")
    print(f"rponta = {rp*1e3:.2f} mm")
    print(f"Fator de amplificação Eponta/Ecorpo ≈ {fator:.0f}")

    caminho = graficos.plot_efeito_ponta(r, V, E, Req, rp)
    return {"fator": fator, "grafico": caminho}


def experimento_4B():
    """Distância de arco e energia ESD."""
    print("\n=== Experimento 4B — ESD e energia de pulso ===")
    Req = dados.R_EQ_CHASSI_CENARIO
    C = fisica.capacitancia_esferica(Req)
    print(f"C_chassi ≈ {C*1e12:.1f} pF (modelo esférico)")
    print("V (V) | d_arco (mm) | U_ESD (µJ)")

    darcos, Uesds = [], []
    for V in dados.V_ESD_CENARIOS:
        d = fisica.distancia_arco(V)
        U = fisica.energia_esd(C, V)
        darcos.append(d)
        Uesds.append(U)
        print(f"{V:5.0f} | {d*1e3:9.2f} | {U*1e6:10.2f}")

    caminho = graficos.plot_esd(dados.V_ESD_CENARIOS, darcos, Uesds)
    print("NOTA: Potenciais 500–8000 V são cenários hipotéticos; d=V/Erupt é estimativa idealizada, não distância real de arco no robô.")
    return {"C": C, "darcos": darcos, "Uesds": Uesds, "grafico": caminho}


def run_bloco4():
    """Executa todos os experimentos do Bloco 4."""
    print("\n" + "=" * 60)
    print("BLOCO 4 — Efeito ponta e ESD")
    print("=" * 60)
    r = {}
    r["4A"] = experimento_4A()
    r["4B"] = experimento_4B()
    return r
