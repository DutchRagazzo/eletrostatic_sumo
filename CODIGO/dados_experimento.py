# -*- coding: utf-8 -*-
"""Parâmetros do VON BONAPARTE.

Convenção de origem (campo "[X]" nos comentários):
  [A] confirmado ou informado pela equipe (inclui aproximações adotadas pela equipe);
  [B] extraído de datasheet oficial;
  [C] valor de literatura técnica ou referência de projeto;
  [D] parâmetro hipotético de simulação (não é medição);
  [E] não determinado; depende de medição ou identificação futura.

Métodos de medição geométrica: o paquímetro não estava disponível no momento da
caracterização. As dimensões foram obtidas dos dados registrados na compra dos
componentes e conferidas com régua. Os valores derivados dessas fontes são
aproximações adotadas pela equipe.

Valores D nunca devem ser apresentados como medições do protótipo.
Parâmetros editáveis: alterar apenas este arquivo.
"""
import numpy as np

EPS0 = 8.854187817e-12          # F/m (C, CODATA)
K_COULOMB = 8.9875517923e9      # N m²/C² (C)
E_RUP_AR = 3.0e6                # V/m, rigidez dielétrica de referência do ar seco (C)

# ---------------------------------------------------------------- Alimentação
V_BAT_NOM = 7.4                 # V, tensão nominal da bateria Li-ion 2S (A)
V_BAT_MAX = 8.4                 # V, tensão máxima da bateria Li-ion 2S (A)
V_BAT_REFERENCIA_GND = 0.0      # V, referência VGND adotada (A)
CAPACIDADE_BAT_mAh = 2500       # mAh, carga eletroquímica (A); NÃO é capacitância em farads
# Células 18650 (diâmetro 18 mm e comprimento 65 mm, informados pela equipe, A). Bateria 2S = 2 células em série;
# arranjo físico do pack ainda não confirmado (E).
N_CELULAS_SERIE = 2
CELULA_18650_DIAMETRO = 18e-3   # m (A)
CELULA_18650_COMPRIMENTO = 65e-3  # m (A)
# Arranjo confirmado pela equipe: duas células lado a lado, pack de 65 mm x 36 mm (A).
# Separador (película polimérica microporosa, não a fita niquelada, que é a aba de conexão)
# e eletrólito internos da célula selada: εr e rigidez NÃO determinados.
# Dimensões externas do pack: 65 mm x 36 mm, células lado a lado (A).
EPS_R_SEPARADOR_ELETROLITO = None  # E
ERUP_SEPARADOR_ELETROLITO = None   # E

V_LOGIC = 5.0                   # V, saída USB da lógica (A)
# Power bank: item pessoal de integrante, NÃO adquirido pelo projeto. Modelo, capacidade
# e dimensões não são dados da equipe [E] e não entram no modelo (a lógica é tratada como 5 V).
POWERBANK_CAPACIDADE_mAh = None  # E, não determinado (item pessoal)
POWERBANK_DIMENSOES = None       # E, não determinado (item pessoal)
# Fonte alternativa: bateria de 9 V recarregável pelo conector P4
V_LOGICA_ALTERNATIVA = 9.0      # V (A)
CAPACIDADE_BAT_9V_mAh = 250     # mAh, capacidade exata informada pela equipe (A)

# ---------------------------------------------------------------- Motores
V_MOTOR_NOM = 6.0               # V, tensão nominal informada (A); não verificada por datasheet
DIAMETRO_CARCACA_MOTOR = 0.037  # m, diâmetro aproximado do conjunto (A)
RPM_MOTOR = 200                 # rpm, velocidade informada (A)
REDUCAO_MOTOR = 30              # relação de redução 30:1 informada (A)
TORQUE_KGF_CM = 1.7             # kgf·cm, torque informado (A); não usar como dado certificado
# Família mecânica de referência JGB37-520 (1:30). Correspondência com o modelo
# Mingzhe NÃO demonstrada: os valores abaixo são referência dimensional de família [C].
MOTOR_REF_DIAM_REDUTOR = 37e-3        # m, caixa de redução Ø37 (tolerância −0,36 mm) (C)
MOTOR_REF_DIAM_CORPO = 33e-3          # m, corpo do motor (C)
MOTOR_REF_COMP_REDUTOR = 22.0e-3      # m, caixa de redução para 30:1 (C)
MOTOR_REF_COMP_CORPO = 22.7e-3        # m (C)
MOTOR_REF_COMP_CARCACA = 44.7e-3      # m, sem eixo e sem encoder (C)
MOTOR_REF_EIXO_DIAM = 6e-3            # m, eixo excêntrico de saída Ø6 mm, perfil D (C)
MOTOR_REF_EIXO_COMP = 15.5e-3         # m (C)
MOTOR_REF_COMP_PONTA_A_PONTA = 60.2e-3  # m (C)
MOTOR_REF_FURACAO_CIRCULO = 31e-3     # m, 6 × M3 em círculo de 31 mm (C)
# Isolamento interno do motor: geometria NÃO medida (conjunto selado); cenários hipotéticos
D_VERNIZ_CENARIO = 50e-6        # m (D)
D_AR_CENARIO = 100e-6           # m (D)
EPS_R_VERNIZ_CENARIO = 3.5      # (D)
EPS_R_AR = 1.0006               # ar ambiente (C, Tabela 1 do Caderno-Guia)

# ---------------------------------------------------------------- Drivers BTS7960 (módulo IBT-2 completo)
# Tensão de barramento = bateria 2S (7,4–8,4 V). Não confundir com os 6 V nominais
# dos motores sob chaveamento PWM. Os bornes B+ e B- não são acessíveis sem desmontar
# a estrutura; a leitura direta em circuito fechado sofre interferência de
# semicondutores e capacitores em paralelo.
BTS_N_MODULOS = 2
BTS_C_BULK_REFERENCIA = 470e-6   # F por módulo, eletrolítico de barramento do projeto IBT-2 (C); lotes variam
BTS_C_BULK_SOMA_REFERENCIA = BTS_N_MODULOS * BTS_C_BULK_REFERENCIA  # 940 µF (C, com ressalva [E])
BTS_C_DESACOPLAMENTO_CI = 470e-9  # F entre VS e GND por CI, recomendado no datasheet (B)
BTS_CI_POR_MODULO = 2
BTS_PCB_LADO = 50e-3              # m, PCB padrão aproximada (C)
BTS_ALTURA_COM_DISSIPADOR = (43e-3, 48e-3)  # m (C)
BTS_PASSO_BORNES = 5.08e-3        # m, centro a centro dos bornes de potência (D; típico 5,0/5,08 ou 7,62 mm)
BTS_DIST_MIN_TRILHAS = None       # m, distância mínima borda a borda entre trilhas de potência (E; sem Gerber)
C_EQ_REAL = None                  # F, capacitância real do barramento (E; ler marcações ou medir)

# ---------------------------------------------------------------- Cabos
AREA_CONDUTOR_POT = 2.5e-6      # m², seção nominal do condutor de potência (A); NÃO é diâmetro
RAIO_CONDUTOR_EQ = np.sqrt(AREA_CONDUTOR_POT / np.pi)  # m, raio equivalente circular (0,892 mm)
# Diâmetro externo do cabo isolado: aproximação adotada pela equipe pela espessura da
# capa isolante (isolação padrão residencial), com base nos dados de compra e régua.
DIAMETRO_EXTERNO_CABO_POT = 2.7e-3  # m (A, aproximação adotada pela equipe)
RAIO_ISOLANTE_B_CENARIO = DIAMETRO_EXTERNO_CABO_POT / 2  # m, raio externo b = 1,35 mm
EPS_R_ISOLANTE_CENARIO = 3.0    # (D), valor de varredura genérico; NÃO é propriedade confirmada da fita isolante
COMPRIMENTO_CABO_CENARIO = 0.30 # m (D, exemplo de sensibilidade; medir no robô)
DV_DT_CENARIOS = [1e6, 1e7, 1e8]    # V/s, cenários (D)
R_FONTE_CENARIOS = [0.1, 1.0, 10.0] # ohm, sensibilidade; impedância real desconhecida (D)
# Sinal (jumpers Dupont de kit para Arduino; modelo exato não identificado)
PASSO_CONECTOR_SINAL = 2.54e-3  # m, passo do conector (C)
BITOLA_SINAL_AWG = (24, 28)     # AWG, faixa comercial típica (C)
EPS_R_PVC_SINAL = 3.5           # isolação PVC de jumper, literatura (C)

# Fita isolante preta comum (PVC): marca, espessura comprimida e rigidez NÃO determinadas
FITA_VOLTAS_NOS_PONTOS = 2      # voltas aplicadas nos pontos de isolamento (A)
FITA_ESPESSURA_CAMADA = (0.13e-3, 0.15e-3)  # m por camada, nominal comercial (C)
FITA_LARGURA = 19e-3            # m, largura padrão (C)
FITA_ESPESSURA_ACUMULADA = (2*0.13e-3, 2*0.15e-3)  # m, 2·d1 (C)
EPS_R_PVC = 3.5                 # PVC, Tabela 1 do Caderno-Guia (C)
EPS_R_PVC_PLASTIFICADO = (4.0, 8.0)  # faixa segundo norma IEC 250 (C)
EPS_R_FITA = None               # E: não atribuir à fita comum sem ficha técnica

# ---------------------------------------------------------------- Placa de distribuição (fenolite cobreado)
FENOLITE_COMPRIMENTO = 0.070    # m (A, dados de compra, conferido com régua)
FENOLITE_LARGURA = 0.050        # m (A)
FENOLITE_AREA = FENOLITE_COMPRIMENTO * FENOLITE_LARGURA  # 3,50×10⁻³ m² (A)
FENOLITE_ESPESSURA = 1.5e-3     # m, aproximação adotada pela equipe (A); sem paquímetro
EPS_R_FENOLITE = None           # E: sem ficha do laminado; não atribuir
PASSO_ILHAS_BARRAMENTOS = 2.54e-3   # m, passo padrão de ilhas/trilhas (A/C)
DIST_MIN_BARRAMENTOS = 5.0e-3   # m, distância mínima entre barramentos 5 V e GND (A)
ESPESSURA_COBRE = 35e-6         # m, folha de cobre 1 oz/ft² padrão comercial (C)
ESPESSURA_FENOLITE = FENOLITE_ESPESSURA  # compatibilidade com código anterior
RESINA_FENOLICA = None          # E

# ---------------------------------------------------------------- Chassi, rampa e MDF
MDF_ESPESSURA = 6e-3            # m (A)
MDF_EPS_R = "dependente da umidade e da frequência; não atribuído (C: Zhou et al., 2013; E: umidade real)"
RAMPA_ESPESSURA = 2e-3          # m (A)
RAMPA_ANGULO_GRAUS = 30.0       # graus, aproximado (A)
RAMPA_COMPRIMENTO = 0.20        # m (A), derivado de altura 10 cm / sen 30°
RAMPA_ALTURA = 0.10             # m (A)
CHASSI_BASE = (0.20, 0.19)      # m, dimensões aproximadas (A)

# ---------------------------------------------------------------- Bloco 3: capacitâncias hipotéticas
C_EQ_CENARIOS = [10e-6, 47e-6, 100e-6, 220e-6]  # F, cenários paramétricos (D)
C_REF_PRE_CARGA = 100e-6        # F, cenário para o gráfico da pré-carga (D)
R_PRE_CARGA = [0.1, 1.0, 10.0, 47.0]  # ohm, conforme roteiro
V_FONTE_PRE = V_BAT_MAX         # V (A)
V_DESCARGA_ALVO = 12.0          # V, conforme roteiro
T_DESCARGA_ALVO = 5.0           # s, conforme roteiro

# ---------------------------------------------------------------- Bloco 4: conjunto metálico exposto
R_EQ_CHASSI_CENARIO = 0.10      # m, esfera equivalente hipotética (D)
R_PONTA_CENARIO = 0.5e-3        # m, raio de curvatura hipotético; medir aresta/parafuso (D)
V_ESD_CENARIOS = np.array([500, 1000, 2000, 4000, 8000])  # V, cenários do roteiro (D)

# ---------------------------------------------------------------- Bloco 5: invólucro proposto (não existe no robô)
L_COMP_CENARIO = 0.18           # m (D)
W_COMP_CENARIO = 0.16           # m (D)
W_ABERTURA_CENARIO = 0.02       # m (D)


def resumo_parametros():
    """Imprime os dados confirmados e as hipóteses usadas na execução."""
    print('VON BONAPARTE — dados confirmados e hipóteses')
    print(f'Bateria 2S: {V_BAT_NOM:.1f} V nominal; {V_BAT_MAX:.1f} V máxima, VGND = {V_BAT_REFERENCIA_GND:.1f} V (A)')
    print(f'Lógica: {V_LOGIC:.1f} V via USB (A); motor: {V_MOTOR_NOM:.1f} V informado (A)')
    print(f'Condutor de potência: seção {AREA_CONDUTOR_POT*1e6:.1f} mm² (A); diâmetro externo {DIAMETRO_EXTERNO_CABO_POT*1e3:.1f} mm (A, aproximação)')
    print(f'Placa de fenolite: {FENOLITE_COMPRIMENTO*100:.1f} × {FENOLITE_LARGURA*100:.1f} cm (A); espessura {FENOLITE_ESPESSURA*1e3:.1f} mm (A, aproximação)')
    print('Capacitância real do barramento: DESCONHECIDA (E)')
    print('Fita isolante preta comum: marca, espessura comprimida e permissividade não identificadas (E)')
    print('Permissividade específica do fenolite: não identificada (E)')
