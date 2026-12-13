# -*- coding: utf-8 -*-
"""Validação analítico-numérica e exportação tabular do projeto.
Usa SciPy para integração/EDO e Pandas para gerar CSV reproduzível.
"""
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.integrate import quad, solve_ivp
import dados_experimento as d
import fisica


def _validacao_coaxial(n):
    """Resolve Laplace numa seção de cilindros coaxiais e compara com a solução analítica."""
    from scipy.interpolate import RegularGridInterpolator
    import matematica_numerica as mn
    a = d.RAIO_CONDUTOR_EQ; b = d.RAIO_ISOLANTE_B_CENARIO; V0 = d.V_BAT_MAX
    L = 1.1*b
    X, Y, V, dx, dy = mn.criar_malha_retangular(n, n, 2*L, 2*L)
    X = X - L; Y = Y - L
    R = np.hypot(X, Y)
    interno = R <= a; externo = R >= b
    fixa = interno | externo
    V[interno] = V0; V[externo] = 0.0
    V, _ = mn.resolver_laplace_2d(V, fixa)
    # (i) potencial no ponto r=(a+b)/2 sobre o eixo x
    r_p = 0.5*(a+b)
    interp = RegularGridInterpolator((Y[:, 0], X[0, :]), V)
    v_num = float(interp([[0.0, r_p]])[0])
    v_ana = V0*np.log(b/r_p)/np.log(b/a)
    # (ii) desvio angular entre E e a direção radial, longe das bordas em escada
    Ex, Ey = mn.calcular_campo_eletrico(V, dx, dy)
    # Zona de amostragem: 15% afastada de cada superfície, dentro do dielétrico.
    # (A faixa absoluta 1,4a–0,85b ficou vazia com b/a ≈ 1,5.)
    folga = 0.15*(b-a)
    zona = (R > a+folga) & (R < b-folga)
    cos = (Ex*X + Ey*Y)[zona]/(np.hypot(Ex, Ey)[zona]*R[zona])
    ang = np.degrees(np.arccos(np.clip(cos, -1, 1)))
    return [
        {"teste": f"2A_Laplace_coaxial_V(r)_n={n}", "analitico": v_ana, "numerico": v_num,
         "erro_relativo_pct": abs(v_num-v_ana)/v_ana*100, "unidade": "V"},
        {"teste": f"2A_E_vs_direcao_radial_n={n}", "analitico": 0.0, "numerico": float(np.mean(ang)),
         "erro_relativo_pct": np.nan, "unidade": "desvio_angular_medio_graus (E deve ser normal às equipotenciais)"},
    ]


def executar_validacoes(resultados):
    linhas = []
    # Bloco 1: dielétricos em série — soma das quedas de potencial.
    E1, E2 = fisica.campo_dieletricos_serie(d.V_MOTOR_NOM, d.D_AR_CENARIO,
        d.EPS_R_AR, d.D_VERNIZ_CENARIO, d.EPS_R_VERNIZ_CENARIO)
    V_ar = E1*d.D_AR_CENARIO; V_verniz = E2*d.D_VERNIZ_CENARIO
    V_soma = V_ar + V_verniz
    linhas.append({"teste":"1A_soma_quedas","analitico":d.V_MOTOR_NOM,
        "numerico":V_soma,"erro_relativo_pct":abs(V_soma-d.V_MOTOR_NOM)/d.V_MOTOR_NOM*100,
        "unidade":"V"})
    # Bloco 1A, Equação (3): σ na interface deve coincidir pelos dois lados (continuidade de D_n)
    # e V0 = σ/(C/A) deve reproduzir a tensão aplicada.
    s1 = d.EPS0*d.EPS_R_AR*E1; s2 = d.EPS0*d.EPS_R_VERNIZ_CENARIO*E2
    linhas.append({"teste":"1A_continuidade_sigma_ar_vs_verniz","analitico":s1,"numerico":s2,
        "erro_relativo_pct":abs(s2-s1)/abs(s1)*100,"unidade":"C/m²"})
    CA = d.EPS0/(d.D_AR_CENARIO/d.EPS_R_AR + d.D_VERNIZ_CENARIO/d.EPS_R_VERNIZ_CENARIO)
    linhas.append({"teste":"1A_V0_igual_sigma_sobre_CA","analitico":d.V_MOTOR_NOM,
        "numerico":s1/CA,"erro_relativo_pct":abs(s1/CA-d.V_MOTOR_NOM)/d.V_MOTOR_NOM*100,"unidade":"V"})
    # Bloco 2: integral radial do campo contra solução fechada.
    a=d.RAIO_CONDUTOR_EQ; b=d.RAIO_ISOLANTE_B_CENARIO; V0=d.V_BAT_MAX; er=d.EPS_R_ISOLANTE_CENARIO
    integral, _ = quad(lambda r: float(fisica.campo_coaxial(r,a,b,V0,er)), a, b)
    linhas.append({"teste":"2A_integral_E_dr","analitico":V0,"numerico":integral,
        "erro_relativo_pct":abs(integral-V0)/V0*100,"unidade":"V"})
    # Bloco 3: EDO RC integrada com solve_ivp e comparada à solução analítica.
    C=100e-6; R=10.0; Vs=d.V_FONTE_PRE; tau=R*C; t_eval=np.linspace(0,8*tau,401)
    sol=solve_ivp(lambda t,y: [(Vs-y[0])/(R*C)], (0,8*tau), [0.0], t_eval=t_eval,
                  rtol=1e-10, atol=1e-12)
    v_anal=Vs*(1-np.exp(-t_eval/tau)); erro=float(np.max(np.abs(sol.y[0]-v_anal)))
    linhas.append({"teste":"3B_RC_solve_ivp","analitico":0.0,"numerico":erro,
        "erro_relativo_pct":np.nan,"unidade":"erro_abs_max_V"})
    # Bloco 1C: convergência baseada no potencial no mesmo ponto físico.
    conv=resultados.get("bloco1",{}).get("1C",{}).get("convergencia",[])
    if conv:
        ref=conv[-1]["V_probe_V"]
        for item in conv[:-1]:
            linhas.append({"teste":f"1C_Vprobe_{item['malha']}x{item['malha']}_vs_malha_{conv[-1]['malha']}",
                "analitico":ref,"numerico":item["V_probe_V"],
                "erro_relativo_pct":abs(item["V_probe_V"]-ref)/max(abs(ref),1e-15)*100,
                "unidade":"V (referência = malha mais fina, não solução analítica)"})
    # Validação do solver de Laplace contra a solução analítica do capacitor cilíndrico:
    # V(r)=V0 ln(b/r)/ln(b/a). Também mede o desvio angular entre E numérico e a direção
    # radial (normal às equipotenciais, que são círculos): é a checagem quantitativa de E ⟂ equipotenciais.
    for n in (50, 100, 200):
        linhas.extend(_validacao_coaxial(n))
    out=Path(__file__).resolve().parent/"resultados"
    out.mkdir(exist_ok=True)
    df=pd.DataFrame(linhas)
    df.to_csv(out/"validacao_analitico_numerica.csv",index=False,encoding="utf-8-sig")
    return df
