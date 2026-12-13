# -*- coding: utf-8 -*-
"""Bloco 3 — energia capacitiva e transientes RC.
A capacitância real dos módulos não foi identificada: todos os resultados são
apresentados como cenários, nunca como medição do robô.
"""
import numpy as np
import dados_experimento as dados
import fisica
import graficos

def experimento_3A():
    print("\n=== 3A — Energia armazenada (varredura de capacitância) ===")
    rows=[]
    for C in dados.C_EQ_CENARIOS:
        V=dados.V_BAT_MAX; Q=fisica.carga_capacitor(C,V); U=fisica.energia_capacitor(C,V)
        rows.append({"C_F":C,"Q_C":Q,"U_J":U,"V_V":V})
        print(f"C cenário={C*1e6:6.1f} µF | Q={Q*1e6:8.2f} µC | U={U*1e3:7.3f} mJ")
    print("C real e volume físico dos capacitores: DESCONHECIDOS; densidade u=U/volume não calculada.")
    return {"cenarios":rows}

def experimento_3B():
    print("\n=== 3B — Pré-carga RC (cenários) ===")
    C_ref=getattr(dados, "C_REF_PRE_CARGA", 100e-6)  # cenário editável, nunca atribuído ao BTS7960
    resultados=[]
    for R in dados.R_PRE_CARGA:
        tau=R*C_ref; t=np.linspace(0,8*tau,400)
        VC,I,_=fisica.transiente_rc(C_ref,R,dados.V_FONTE_PRE,t)
        Ufinal=fisica.energia_capacitor(C_ref,dados.V_FONTE_PRE)
        Ediss=Ufinal  # carga ideal RC a partir de 0 V: metade da energia fornecida vai ao C
        Wfonte=2*Ufinal
        print(f"R={R:4g} Ω | τ={tau*1e3:.4f} ms | U_C={Ufinal*1e3:.4f} mJ | E_R={Ediss*1e3:.4f} mJ | Wfonte={Wfonte*1e3:.4f} mJ")
        resultados.append({"R":R,"t":t,"VC":VC,"I":I})
    caminho=graficos.plot_pre_carga(resultados)
    print("C=100 µF foi escolhido apenas como cenário gráfico. Repetir com C medido.")
    print("A Figura 4 não traz E(t): a espessura dielétrica dos capacitores internos do módulo não foi caracterizada.")
    return {"resultados":resultados,"grafico":caminho}

def experimento_3C():
    print("\n=== 3C — Descarga abaixo de 12 V em até 5 s ===")
    V0=dados.V_BAT_MAX; alvo=dados.V_DESCARGA_ALVO
    if V0 <= alvo:
        print(f"Não se exige resistor de sangria para o limite especificado: V0 máximo={V0:.1f} V < {alvo:.1f} V.")
        print("A conclusão vale para o barramento alimentado diretamente pela bateria 2S, sem conversor elevador.")
        print("Se houver outro estágio/fonte com tensão >12 V, medir V0 e C e recalcular R=-t/[C ln(Valvo/V0)].")
        return {"aplicavel":False,"R_bleeder":None}
    C=dados.C_EQ_REAL
    if C is None:
        print("Não é possível dimensionar R: capacitância real não identificada.")
        return {"aplicavel":True,"R_bleeder":None}
    R=fisica.resistor_sangria(C,V0,alvo,dados.T_DESCARGA_ALVO)
    return {"aplicavel":True,"R_bleeder":R}

def run_bloco3():
    print("\n"+"="*60+"\nBLOCO 3 — Energia eletrostática\n"+"="*60)
    return {"3A":experimento_3A(),"3B":experimento_3B(),"3C":experimento_3C()}
