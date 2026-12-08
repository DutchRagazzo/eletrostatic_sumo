# -*- coding: utf-8 -*-
"""Bloco 5 — Blindagem eletrostática: solução numérica 2D de Laplace.

Casca aterrada: V=0. Casca isolada e neutra: V=Vs calculado pela condição de carga líquida nula
(superposição de duas soluções de Laplace). Casca com abertura: aterrada, com vão na parede esquerda.

A casca condutora é representada apenas pelas paredes; a cavidade é uma
região livre. Uma casca fechada neutra e isolada também blinda o interior
na eletrostática (sem cargas dentro). Aterramento fixa V da casca, mas não
é condição necessária para E_int = 0.
"""
import numpy as np
import dados_experimento as dados
import matematica_numerica as num
import graficos

V_EXTERNO = 20.0  # V na borda esquerda; demais bordas em 0 V (campo externo imposto)


def _montar(tipo, nx, ny, v_ext, v_casca):
    """Monta malha, condições de contorno e máscaras da casca e da cavidade."""
    Lx, Ly = 1.0, 0.8
    X, Y, V, dx, dy = num.criar_malha_retangular(nx, ny, Lx, Ly)
    fixa = np.zeros((ny, nx), dtype=bool)
    V[:, 0] = v_ext; V[:, -1] = 0.0
    fixa[:, 0] = True; fixa[:, -1] = True
    V[0, :] = 0.0; V[-1, :] = 0.0
    fixa[0, :] = True; fixa[-1, :] = True
    # Casca retangular oca: apenas a parede é condutora; a cavidade é região livre.
    i0, i1 = int(nx*0.31), int(nx*0.69)
    j0, j1 = int(ny*0.24), int(ny*0.76)
    esp = 2
    parede = np.zeros((ny, nx), dtype=bool)
    parede[j0:j0+esp+1, i0:i1+1] = True
    parede[j1-esp:j1+1, i0:i1+1] = True
    parede[j0:j1+1, i0:i0+esp+1] = True
    parede[j0:j1+1, i1-esp:i1+1] = True
    if tipo == "abertura":
        meio = (j0+j1)//2
        fracao = min(0.45, max(0.02, dados.W_ABERTURA_CENARIO/dados.W_COMP_CENARIO))
        largura = max(2, int((j1-j0)*fracao/2))
        parede[meio-largura:meio+largura+1, i0:i0+esp+1] = False
    V[parede] = v_casca; fixa[parede] = True
    interior = np.zeros_like(parede)
    interior[j0+esp+1:j1-esp, i0+esp+1:i1-esp] = True
    return X, Y, V, fixa, dx, dy, parede, interior


def _carga_casca(V, parede):
    """Fluxo discreto sobre a casca (proporcional à carga líquida): soma de (V_casca - V_vizinho)."""
    q = 0.0
    ny, nx = V.shape
    for j, i in np.argwhere(parede):
        for dj, di in ((0, 1), (0, -1), (1, 0), (-1, 0)):
            jj, ii = j+dj, i+di
            if 0 <= jj < ny and 0 <= ii < nx and not parede[jj, ii]:
                q += V[j, i] - V[jj, ii]
    return q


def _simular_geometria(tipo, nx=121, ny=91):
    if tipo not in ("aterrada", "flutuante", "abertura"):
        raise ValueError("tipo deve ser aterrada, flutuante ou abertura")
    X, Y, V0, fixa, dx, dy, parede, interior = _montar(tipo, nx, ny, V_EXTERNO, 0.0)
    V, n_iter = num.resolver_laplace_2d(V0, fixa, tol=1e-5, max_iter=12000)
    v_casca = 0.0
    if tipo == "flutuante":
        # Casca isolada e neutra: o potencial Vs é a incógnita que anula a carga líquida.
        # Por linearidade, V = V_a (casca em 0 V, campo externo) + Vs * V_b (casca em 1 V, sem campo externo).
        _, _, Vb0, fixa_b, _, _, _, _ = _montar(tipo, nx, ny, 0.0, 1.0)
        Vb, _ = num.resolver_laplace_2d(Vb0, fixa_b, tol=1e-5, max_iter=12000)
        v_casca = -_carga_casca(V, parede)/_carga_casca(Vb, parede)
        V = V + v_casca*Vb
    Ex, Ey = num.calcular_campo_eletrico(V, dx, dy)
    Emag = np.hypot(Ex, Ey)
    E_int = Emag[interior]
    E_ext = V_EXTERNO/1.0   # campo externo médio de referência: ΔV/Lx (V/m, Lx = 1 m normalizado)
    return {"X": X, "Y": Y, "V": V, "Ex": Ex, "Ey": Ey, "Emag": Emag,
            "parede": parede, "interior": interior, "n_iter": n_iter,
            "V_casca": float(v_casca), "carga_residual": float(_carga_casca(V, parede)),
            "E_medio_int": float(np.mean(E_int)) if E_int.size else 0.0,
            "razao_E_int_ext": float(np.mean(E_int)/E_ext) if E_int.size else 0.0,
            "tipo": tipo}

def experimento_5A():
    print("\n=== Experimento 5A — Blindagem eletrostática 2D ===")
    resultados={}
    for tipo in ("aterrada","flutuante","abertura"):
        res=_simular_geometria(tipo)
        print(f"{tipo}: V_casca={res['V_casca']:.3f} V | |E| médio na cavidade ≈ {res['E_medio_int']:.3e} V/m "
              f"({res['razao_E_int_ext']:.2e} × campo externo médio) | carga líquida da casca (u.a.) = {res['carga_residual']:.2e}")
        resultados[tipo]=res
    caminho=graficos.plot_blindagem(resultados)
    print("NOTA: a gaiola não existe no robô atual; é uma proposta de melhoria.")
    print("Física: casca fechada aterrada (V=0) ou isolada e neutra (V=Vs, com carga líquida nula) blinda a cavidade; a abertura permite penetração do campo.")
    print("Limitação: modelo eletrostático 2D idealizado (malha 121x91, Dirichlet nas bordas); não representa 3D, transientes de PWM nem EMI.")
    return {"resultados":resultados,"grafico":caminho}

def run_bloco5():
    print("\n"+"="*60+"\nBLOCO 5 — Blindagem eletrostática\n"+"="*60)
    return {"5A":experimento_5A()}
