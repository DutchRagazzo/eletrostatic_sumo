# -*- coding: utf-8 -*-
"""
matematica_numerica.py
======================
Métodos numéricos para eletrostática:

  - Resolução da equação de Laplace 2D por diferenças finitas
  - Cálculo numérico do gradiente (campo elétrico E = -∇V)
  - Utilitários de malha e convergência
"""

import numpy as np


def resolver_laplace_2d(V, mascara_fixa, tol=1e-5, max_iter=5000):
    """Resolve Laplace em malha regular com condições de Dirichlet.

    Monta o sistema esparso do stencil de cinco pontos e resolve por
    scipy.sparse.linalg.spsolve. O segundo retorno é 1 (uma solução direta),
    não uma contagem fictícia de iterações.
    """
    import scipy.sparse as sp
    import scipy.sparse.linalg as spla
    V = np.asarray(V, dtype=float).copy()
    fixa = np.asarray(mascara_fixa, dtype=bool)
    if V.ndim != 2 or fixa.shape != V.shape:
        raise ValueError("V e mascara_fixa devem ser matrizes 2D de mesma forma")
    ny, nx = V.shape
    livre = ~fixa
    livre[0, :] = False; livre[-1, :] = False
    livre[:, 0] = False; livre[:, -1] = False
    pontos = np.argwhere(livre)
    if len(pontos) == 0:
        return V, 1
    indice = -np.ones((ny, nx), dtype=int)
    for k, (j, i) in enumerate(pontos): indice[j, i] = k
    rows=[]; cols=[]; vals=[]; rhs=np.zeros(len(pontos))
    vizinhos=((0,1),(0,-1),(1,0),(-1,0))
    for k,(j,i) in enumerate(pontos):
        rows.append(k); cols.append(k); vals.append(4.0)
        for dj,di in vizinhos:
            jj,ii=j+dj,i+di
            q=indice[jj,ii]
            if q >= 0:
                rows.append(k); cols.append(q); vals.append(-1.0)
            else:
                rhs[k] += V[jj,ii]
    A=sp.csr_matrix((vals,(rows,cols)),shape=(len(pontos),len(pontos)))
    sol=spla.spsolve(A,rhs)
    for k,(j,i) in enumerate(pontos): V[j,i]=sol[k]
    # Verificação independente do resíduo discreto nos nós livres.
    lap=4*V[1:-1,1:-1]-V[1:-1,2:]-V[1:-1,:-2]-V[2:,1:-1]-V[:-2,1:-1]
    if np.max(np.abs(lap[livre[1:-1,1:-1]])) > max(tol*10,1e-7):
        raise RuntimeError("Resíduo da solução de Laplace excedeu a tolerância")
    return V, 1

def calcular_campo_eletrico(V, dx, dy):
    """
    Calcula Ex, Ey = -∂V/∂x, -∂V/∂y por diferenças centradas.

    Nas bordas usa diferenças progressivas/regressivas.
    """
    Ey, Ex = np.gradient(-V, dy, dx)  # np.gradient retorna (d/dy, d/dx)
    # Correção de sinal: E = -∇V  →  já passamos -V, então Ex/Ey estão corretos
    return Ex, Ey


def criar_malha_retangular(nx, ny, Lx, Ly):
    """
    Cria coordenadas e malha vazia de potencial.
    Retorna X, Y, V, dx, dy.
    """
    x = np.linspace(0, Lx, nx)
    y = np.linspace(0, Ly, ny)
    X, Y = np.meshgrid(x, y)
    V = np.zeros((ny, nx))
    dx = Lx / (nx - 1)
    dy = Ly / (ny - 1)
    return X, Y, V, dx, dy


def estudo_convergencia_malha(resolver_func, resolucoes=(50, 100, 200)):
    """
    Executa a mesma geometria em várias resoluções e retorna
    lista de (n, valor_referencia) para análise de convergência.
    """
    resultados = []
    for n in resolucoes:
        val = resolver_func(n)
        resultados.append((n, val))
    return resultados
