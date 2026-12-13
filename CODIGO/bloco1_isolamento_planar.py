# -*- coding: utf-8 -*-
"""
bloco1_isolamento_planar.py
===========================
Bloco 1 — Distribuição planar de potencial e campo elétrico
no isolamento de motores e barramentos.

Experimentos:
  1A  Estresse dielétrico (verniz + ar)
  1B  Sobretensões PWM
  1C  Mapa 2D (Laplace) da ranhura
"""

import numpy as np
import dados_experimento as dados
import fisica
import matematica_numerica as num
import graficos


def experimento_1A():
    """Perfil V(x) e E(x) no isolamento do motor."""
    print("\n=== Experimento 1A — Estresse dielétrico no isolamento ===")
    V0 = dados.V_MOTOR_NOM
    d1, eps1 = dados.D_AR_CENARIO, dados.EPS_R_AR
    d2, eps2 = dados.D_VERNIZ_CENARIO, dados.EPS_R_VERNIZ_CENARIO

    x, V, E, E1, E2 = fisica.potencial_perfil_planar(V0, d1, eps1, d2, eps2)
    print(f"V0 = {V0} V | d_ar = {d1*1e6:.0f} µm | d_verniz = {d2*1e6:.0f} µm")
    print(f"E_ar     = {E1:.3e} V/m")
    print(f"E_verniz = {E2:.3e} V/m")
    print(f"Razão E_ar/E_verniz = {E1/E2:.2f}  (maior no ar, como esperado)")

    # Grandezas da Equação (3) do Caderno-Guia aplicadas ao cenário 1A:
    # densidade superficial de carga livre na interface σ = ε0·εr1·E1 (= ε0·εr2·E2)
    # e capacitância por unidade de área C/A = ε0 / (d1/εr1 + d2/εr2).
    sigma_1 = dados.EPS0 * eps1 * E1
    sigma_2 = dados.EPS0 * eps2 * E2
    CA = dados.EPS0 / (d1/eps1 + d2/eps2)
    print(f"σ (ar) = ε0·εr1·E1 = {sigma_1:.3e} C/m²; σ (verniz) = ε0·εr2·E2 = {sigma_2:.3e} C/m²")
    print(f"C/A = ε0/(d1/εr1 + d2/εr2) = {CA:.3e} F/m²")
    print("Nota: σ é a carga livre da interface, não carga de polarização; o fator εr entra no cálculo do campo.")

    caminho = graficos.plot_perfil_motor(x, V, E, d1)
    return {"E_ar": E1, "E_verniz": E2, "sigma": sigma_1, "sigma_verniz": sigma_2,
            "CA": CA, "grafico": caminho}


def experimento_1B():
    """Efeito de sobretensões PWM sobre E_ar."""
    print("\n=== Experimento 1B — Sobretensões PWM ===")
    fatores = np.array([1.0, 1.5, 2.0, 2.5])
    V_base = dados.V_MOTOR_NOM
    d1, eps1 = dados.D_AR_CENARIO, dados.EPS_R_AR
    d2, eps2 = dados.D_VERNIZ_CENARIO, dados.EPS_R_VERNIZ_CENARIO

    E_ar_lista = []
    for f in fatores:
        E1, _ = fisica.campo_dieletricos_serie(f * V_base, d1, eps1, d2, eps2)
        E_ar_lista.append(E1)
        print(f"  Fator {f:.1f} → E_ar = {E1:.3e} V/m  "
              f"({'CRÍTICO' if E1 > dados.E_RUP_AR else 'OK'})")

    caminho = graficos.plot_sobretensao(fatores, E_ar_lista, dados.E_RUP_AR)
    return {"fatores": fatores, "E_ar": E_ar_lista, "grafico": caminho}


def experimento_1C():
    """Laplace 2D de fio condutor em cavidade aterrada; geometria idealizada."""
    print("\n=== Experimento 1C — Laplace 2D e convergência ===")
    resultados=[]; ultimo=None
    for n in (50,100,200):
        nx=ny=n; Lx,Ly=2e-3,1.2e-3
        X,Y,V,dx,dy=num.criar_malha_retangular(nx,ny,Lx,Ly)
        V0=dados.V_MOTOR_NOM
        fixa=np.zeros((ny,nx),dtype=bool)
        # Parede/carcaça idealizada: contorno externo aterrado.
        fixa[0,:]=True; fixa[-1,:]=True; fixa[:,0]=True; fixa[:,-1]=True
        V[fixa]=0.0
        # Seção retangular de um condutor energizado (fio/enrolamento).
        cond=(X-1.0e-3)**2+(Y-0.60e-3)**2 <= (0.20e-3)**2
        fixa[cond]=True; V[cond]=V0
        V,n_iter=num.resolver_laplace_2d(V,fixa,tol=1e-6,max_iter=20000)
        Ex,Ey=num.calcular_campo_eletrico(V,dx,dy); Emag=np.hypot(Ex,Ey)
        # Potencial em ponto físico fixo, fora do condutor, para comparação de malha.
        ix=int(round(1.50e-3/dx)); iy=int(round(0.60e-3/dy))
        Vprobe=float(V[iy,ix])
        Emax=float(np.max(Emag[~cond]))
        resultados.append({"malha":n,"solucao_direta":n_iter,"V_probe_V":Vprobe,"Emax_amostra_V_m":Emax})
        print(f"Malha {n}x{n}: V no ponto de prova={Vprobe:.6f} V; |E| máximo amostrado={Emax:.3e} V/m")
        ultimo=(X,Y,V,Ex,Ey)
    X,Y,V,Ex,Ey=ultimo
    caminho=graficos.plot_laplace_2d(X,Y,V,Ex,Ey)
    print("A geometria fio/cavidade é idealizada; cantos vivos elevam o campo e não reproduzem a seção interna medida do motor.")
    print("A comparação de V no mesmo ponto físico é a métrica principal de convergência; Emax depende da resolução perto dos cantos.")
    return {"convergencia":resultados,"grafico":caminho}

def run_bloco1():
    """Executa todos os experimentos do Bloco 1."""
    print("\n" + "=" * 60)
    print("BLOCO 1 — Isolamento planar (motores / barramentos)")
    print("=" * 60)
    r = {}
    r["1A"] = experimento_1A()
    r["1B"] = experimento_1B()
    r["1C"] = experimento_1C()
    return r
