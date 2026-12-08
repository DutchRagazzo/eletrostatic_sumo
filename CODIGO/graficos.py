# -*- coding: utf-8 -*-
"""
graficos.py
===========
Funções de plotagem científica para todos os experimentos.
Salva PNGs em alta resolução na pasta resultados/graficos/.
"""

import os
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from matplotlib import cm

# Pasta de saída (relativa ao diretório do código)
OUT_DIR = Path(__file__).resolve().parent / "resultados" / "graficos"
OUT_DIR.mkdir(parents=True, exist_ok=True)

# Estilo global
plt.rcParams.update({
    "font.size": 11,
    "axes.labelsize": 12,
    "axes.titlesize": 13,
    "figure.dpi": 120,
    "savefig.dpi": 160,
    "savefig.bbox": "tight",
})


def _salvar(fig, nome):
    caminho = OUT_DIR / nome
    fig.savefig(caminho)
    plt.close(fig)
    print(f"  Gráfico salvo: {nome}")
    return str(caminho)


# ---------------------------------------------------------------------------
# BLOCO 1
# ---------------------------------------------------------------------------
def plot_perfil_motor(x, V, E, d1, caminho_nome="bloco1_1A_perfil_motor.png"):
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(7, 6), sharex=True)
    ax1.plot(x * 1e6, V, "b-", lw=2)
    ax1.axvline(d1 * 1e6, color="gray", ls="--", label="Interface ar/verniz")
    ax1.set_ylabel("V (V)")
    ax1.set_title("Perfil de potencial no isolamento do motor")
    ax1.legend(loc="best")
    ax1.grid(True, alpha=0.3)

    ax2.plot(x * 1e6, E / 1e3, "r-", lw=2)
    ax2.axvline(d1 * 1e6, color="gray", ls="--")
    ax2.set_xlabel("x (µm)")
    ax2.set_ylabel("E (kV/m)")
    ax2.set_title("Campo elétrico — concentração no ar")
    ax2.grid(True, alpha=0.3)
    fig.tight_layout()
    return _salvar(fig, caminho_nome)


def plot_sobretensao(fatores, E_ar, E_rup, caminho_nome="bloco1_1B_sobretensao.png"):
    fig, ax = plt.subplots(figsize=(7, 4.5))
    ax.plot(fatores, np.array(E_ar) / 1e6, "o-", color="crimson", lw=2, ms=7)
    ax.axhline(E_rup / 1e6, color="k", ls="--", label=r"$E_{\mathrm{rup,ar}}$")
    ax.set_xlabel(r"Fator de sobretensão PWM ($V_{\mathrm{pico}}/V_{\mathrm{nom}}$)")
    ax.set_ylabel(r"$E_{\mathrm{ar}}$ (MV/m)")
    ax.set_title("Efeito de sobretensões PWM no campo do ar")
    ax.legend()
    ax.grid(True, alpha=0.3)
    fig.tight_layout()
    return _salvar(fig, caminho_nome)


def plot_laplace_2d(X, Y, V, Ex, Ey, caminho_nome="bloco1_1C_laplace_2d.png"):
    fig, ax = plt.subplots(figsize=(7, 5.5))
    cs = ax.contourf(X * 1e3, Y * 1e3, V, levels=20, cmap="viridis")
    plt.colorbar(cs, ax=ax, label="V (V)")
    ax.contour(X * 1e3, Y * 1e3, V, levels=12, colors="white", linewidths=0.55, alpha=0.75)
    # Linhas de campo (streamplot subamostrado)
    skip = max(1, X.shape[0] // 20)
    ax.streamplot(
        X[::skip, ::skip] * 1e3,
        Y[::skip, ::skip] * 1e3,
        Ex[::skip, ::skip],
        Ey[::skip, ::skip],
        color="white",
        density=1.2,
        linewidth=0.7,
        arrowsize=0.8,
    )
    ax.set_xlabel("x (mm)")
    ax.set_ylabel("y (mm)")
    ax.set_title("Mapa 2D — potencial e linhas de campo (ranhura)")
    ax.set_aspect("equal")
    fig.tight_layout()
    return _salvar(fig, caminho_nome)


# ---------------------------------------------------------------------------
# BLOCO 2
# ---------------------------------------------------------------------------
def plot_perfis_cabo(r, V, E, a, b, caminho_nome="bloco2_2A_perfis_cabo.png"):
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))
    ax1.plot(r * 1e3, V, "b-", lw=2)
    ax1.axvline(a * 1e3, color="gray", ls="--", alpha=0.7)
    ax1.axvline(b * 1e3, color="gray", ls="--", alpha=0.7)
    ax1.set_xlabel("r (mm)")
    ax1.set_ylabel("V (V)")
    ax1.set_title("Potencial radial V(r)")
    ax1.grid(True, alpha=0.3)

    ax2.plot(r * 1e3, E / 1e3, "r-", lw=2)
    ax2.axvline(a * 1e3, color="gray", ls="--", alpha=0.7)
    ax2.set_xlabel("r (mm)")
    ax2.set_ylabel("E (kV/m)")
    ax2.set_title(r"$E(r)$ — máximo em $r=a$")
    ax2.grid(True, alpha=0.3)
    fig.tight_layout()
    return _salvar(fig, caminho_nome)


def plot_otimizacao_ba(razoes, E_max, razao_otima, caminho_nome="bloco2_2C_otimizacao.png"):
    fig, ax = plt.subplots(figsize=(7, 4.5))
    ax.plot(razoes, E_max / 1e3, "b-", lw=2)
    ax.axvline(np.e, color="green", ls="--", label=r"$b/a = e \approx 2.718$")
    ax.axvline(razao_otima, color="orange", ls=":", label=f"mínimo numérico = {razao_otima:.3f}")
    ax.set_xlabel("Razão b/a")
    ax.set_ylabel(r"$E_{\max}$ (kV/m)")
    ax.set_title("Otimização da razão geométrica do cabo")
    ax.legend()
    ax.grid(True, alpha=0.3)
    fig.tight_layout()
    return _salvar(fig, caminho_nome)


# ---------------------------------------------------------------------------
# BLOCO 3
# ---------------------------------------------------------------------------
def plot_pre_carga(resultados, caminho_nome="bloco3_3B_pre_carga.png"):
    """
    resultados: lista de dicts com keys 'R', 't', 'VC', 'I'
    """
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(8, 7), sharex=True)
    for res in resultados:
        ax1.plot(res["t"] * 1e3, res["VC"], lw=2, label=f"R = {res['R']} Ω")
        ax2.plot(res["t"] * 1e3, res["I"], lw=2, label=f"R = {res['R']} Ω")
    ax1.set_ylabel(r"$V_C$ (V)")
    ax1.set_title("Transiente de pré-carga do barramento")
    ax1.legend(loc="best", fontsize=9)
    ax1.grid(True, alpha=0.3)
    ax2.set_xlabel("t (ms)")
    ax2.set_ylabel("I (A)")
    ax2.set_title("Corrente de inrush")
    ax2.legend(loc="best", fontsize=9)
    ax2.grid(True, alpha=0.3)
    fig.tight_layout()
    return _salvar(fig, caminho_nome)


# ---------------------------------------------------------------------------
# BLOCO 4
# ---------------------------------------------------------------------------
def plot_efeito_ponta(r, V, E, Req, rponta, caminho_nome="bloco4_4A_efeito_ponta.png"):
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))
    ax1.plot(r * 1e2, V, "b-", lw=2)
    ax1.set_xlabel("r (cm)")
    ax1.set_ylabel("V (V)")
    ax1.set_title("Potencial esférico equivalente")
    ax1.grid(True, alpha=0.3)

    ax2.plot(r * 1e2, E / 1e3, "r-", lw=2)
    ax2.set_xlabel("r (cm)")
    ax2.set_ylabel("E (kV/m)")
    ax2.set_title(f"Campo (fator amplificação ≈ {Req/rponta:.0f})")
    ax2.grid(True, alpha=0.3)
    fig.tight_layout()
    return _salvar(fig, caminho_nome)


def plot_esd(Vs, darcos, Uesds, caminho_nome="bloco4_4B_esd.png"):
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))
    ax1.plot(Vs / 1000, np.array(darcos) * 1e3, "o-", color="darkorange", lw=2)
    ax1.set_xlabel("Vchassi (kV)")
    ax1.set_ylabel(r"$d_{\mathrm{arco}}$ (mm)")
    ax1.set_title("Distância crítica de arco")
    ax1.grid(True, alpha=0.3)

    ax2.plot(Vs / 1000, np.array(Uesds) * 1e6, "s-", color="purple", lw=2)
    ax2.set_xlabel("Vchassi (kV)")
    ax2.set_ylabel(r"$U_{\mathrm{ESD}}$ (µJ)")
    ax2.set_title("Energia liberada no pulso ESD")
    ax2.grid(True, alpha=0.3)
    fig.tight_layout()
    return _salvar(fig, caminho_nome)


# ---------------------------------------------------------------------------
# BLOCO 5
# ---------------------------------------------------------------------------
def plot_blindagem(resultados, caminho_nome="bloco5_5A_blindagem.png"):
    """Potencial e linhas de campo E=-grad(V) para os três invólucros."""
    ordem = ("aterrada", "flutuante", "abertura")
    titulos = {
        "aterrada": "Casca fechada aterrada",
        "flutuante": "Casca fechada isolada/neutra",
        "abertura": "Casca com abertura",
    }
    fig, axes = plt.subplots(1, 3, figsize=(14, 4.6), constrained_layout=True)
    for ax, chave in zip(axes, ordem):
        dados = resultados[chave]
        X, Y, V = dados["X"], dados["Y"], dados["V"]
        cs = ax.contourf(X, Y, V, levels=np.linspace(0, 20, 21), cmap="coolwarm")
        ax.contour(X, Y, V, levels=12, colors="white", linewidths=0.45, alpha=0.55)
        # Streamplot mostra linhas de campo, não linhas equipotenciais.
        Ex = dados["Ex"].copy(); Ey = dados["Ey"].copy()
        parede = dados["parede"]
        Emag = np.hypot(Ex, Ey)
        E_ref = np.percentile(Emag[~parede], 90)
        # Campo numericamente nulo (ruído de ~1e-13 na cavidade fechada) não gera linhas:
        # o streamplot normaliza a direção e inventaria trajetórias sem significado físico.
        nulo = parede | (Emag < 1e-4*E_ref)
        Ex = np.ma.masked_where(nulo, Ex); Ey = np.ma.masked_where(nulo, Ey)
        x = X[0, :]; y = Y[:, 0]
        # Espessura da linha cresce com |E|, para o campo fraco na cavidade não parecer intenso.
        lw = 0.35 + 1.15*np.clip(Emag/E_ref, 0, 1)
        ax.streamplot(x, y, Ex, Ey, density=1.15, color="#172033",
                      linewidth=lw, arrowsize=0.8, minlength=0.08)
        # Desenha a parede condutora e deixa visível o vão do cenário aberto.
        ax.contour(X, Y, parede.astype(float), levels=[0.5], colors="#111827", linewidths=1.3)
        ax.set_title(f"{titulos[chave]}\n$V_{{casca}}$ = {dados['V_casca']:.2f} V", fontsize=10)
        ax.set_xlabel("x (unid. normalizada)")
        ax.set_ylabel("y (unid. normalizada)")
        ax.set_aspect("equal")
        fig.colorbar(cs, ax=ax, fraction=0.046, pad=0.04, label="Potencial V (V)")
    fig.suptitle("Gaiola de Faraday — potencial e linhas do campo elétrico")
    return _salvar(fig, caminho_nome)
