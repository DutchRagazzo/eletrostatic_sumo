# -*- coding: utf-8 -*-
"""Parâmetros do VON BONAPARTE. A=informado/medido; B=datasheet;
C=literatura; D=hipótese de cenário; E=desconhecido/não medido.
Valores D nunca devem ser apresentados como medições do protótipo.
"""
import numpy as np
EPS0 = 8.854187817e-12
K_COULOMB = 8.9875517923e9
E_RUP_AR = 3.0e6  # V/m, aproximação de ar seco em condições usuais (C)

# Alimentação
V_BAT_NOM = 7.4       # V (A)
V_BAT_MAX = 8.4       # V (A)
CAPACIDADE_BAT_mAh = 2500  # mAh (A); NÃO é capacitância em farads
V_LOGIC = 5.0        # V via power bank USB (A)

# Motores Mingzhe: modelo comercial exato não identificado
V_MOTOR_NOM = 6.0    # V informado pela equipe (A, não verificado por datasheet)
DIAMETRO_CARCACA_MOTOR = 0.037  # m aproximado (A)
RPM_MOTOR = 200      # informado (A)
REDUCAO_MOTOR = 30   # informado (A)
TORQUE_KGF_CM = 1.7  # informado/estimado pela equipe; não usar como dado certificado
# Geometria interna do isolamento: NÃO medida; usada apenas em cenários
D_VERNIZ_CENARIO = 50e-6
D_AR_CENARIO = 100e-6
EPS_R_VERNIZ_CENARIO = 3.5
EPS_R_AR = 1.0006

# Cabos: seção dos fios de potência informada; geometria do isolante desconhecida
AREA_CONDUTOR_POT = 2.5e-6  # m² (A)
RAIO_CONDUTOR_EQ = np.sqrt(AREA_CONDUTOR_POT / np.pi)  # raio equivalente circular
RAIO_ISOLANTE_B_CENARIO = RAIO_CONDUTOR_EQ * 2.5  # D, não medido
EPS_R_ISOLANTE_CENARIO = 3.0  # D, valor de varredura genérico; NÃO é propriedade confirmada da fita isolante preta instalada
COMPRIMENTO_CABO_CENARIO = 0.30  # m (D, exemplo de sensibilidade; medir no robô)
DV_DT_CENARIOS = [1e6, 1e7, 1e8]  # V/s, cenários, não medidos
R_FONTE_CENARIOS = [0.1, 1.0, 10.0]  # ohm, sensibilidade; impedância real desconhecida

# Placa de distribuição: substrato de fenolite com trilhas de cobre. Grau/resina e espessura não identificados.
EPS_R_FENOLITE = None  # E: não atribuir permissividade sem ficha do laminado específico
ESPESSURA_FENOLITE = None  # E: medir

# Bloco 3: capacitâncias reais dos módulos BTS7960 e do barramento NÃO identificadas
C_EQ_REAL = None  # E: ler marcações dos capacitores e/ou medir
C_EQ_CENARIOS = [10e-6, 47e-6, 100e-6, 220e-6]  # F, cenários paramétricos (D)
R_PRE_CARGA = [0.1, 1.0, 10.0, 47.0]  # ohm, conforme roteiro
V_FONTE_PRE = V_BAT_MAX
V_DESCARGA_ALVO = 12.0  # V, conforme roteiro
T_DESCARGA_ALVO = 5.0   # s

# Bloco 4: dimensões/conectividade do conjunto metálico ainda não caracterizadas
R_EQ_CHASSI_CENARIO = 0.10  # m, esfera equivalente hipotética (D)
R_PONTA_CENARIO = 0.5e-3    # m, raio hipotético; medir aresta/parafuso (D)
V_ESD_CENARIOS = np.array([500, 1000, 2000, 4000, 8000])  # V, cenários do roteiro; não medidos

# Bloco 5: geometria idealizada de invólucro proposto; não existe no robô atual
L_COMP_CENARIO = 0.18
W_COMP_CENARIO = 0.16
W_ABERTURA_CENARIO = 0.02

def resumo_parametros():
    print('VON BONAPARTE — dados confirmados e hipóteses')
    print(f'Bateria: {V_BAT_NOM:.1f} V nominal; {V_BAT_MAX:.1f} V máxima (A)')
    print(f'Lógica: {V_LOGIC:.1f} V (A); motor: {V_MOTOR_NOM:.1f} V informado (A)')
    print(f'Condutor de potência: seção {AREA_CONDUTOR_POT*1e6:.1f} mm² (A)')
    print('Capacitância real do barramento: DESCONHECIDA (E)')
    print('Isolamento observado nos cabos: fita isolante preta comum; marca/espessura/permissividade desconhecidas (E)')
    print('Placa de distribuição: substrato de fenolite; trilhas condutoras de cobre (A)')
    print('Permissividade específica do fenolite: não identificada (E)')
    print('Isolamento externo dos cabos: fita isolante preta comum; propriedades não identificadas (E)')
