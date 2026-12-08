# -*- coding: utf-8 -*-
"""
main.py
=======
Orquestrador principal do projeto eletrostático VON BONAPARTE.

Este arquivo NÃO contém física nem matemática pesada.
Ele apenas:
  1. Carrega os parâmetros do robô
  2. Chama, em sequência, as funções run_blocoN() de cada módulo
  3. Exibe um resumo final

Estrutura modular (fácil de explicar na arguição):

  dados_experimento.py      → parâmetros físicos do robô (A–E)
  fisica.py                 → equações analíticas (E, V, energia, Gauss…)
  matematica_numerica.py    → Laplace 2D, gradiente, malhas
  graficos.py               → todas as figuras científicas
  bloco1_isolamento_planar.py
  bloco2_simetria_cilindrica.py
  bloco3_energia_capacitiva.py
  bloco4_efeito_ponta_esd.py
  bloco5_blindagem.py
  main.py                   → este arquivo (só orquestra)
"""

import sys
from pathlib import Path

# Garante que o diretório do código está no path
sys.path.insert(0, str(Path(__file__).resolve().parent))

import dados_experimento as dados
from bloco1_isolamento_planar import run_bloco1
from bloco2_simetria_cilindrica import run_bloco2
from bloco3_energia_capacitiva import run_bloco3
from bloco4_efeito_ponta_esd import run_bloco4
from bloco5_blindagem import run_bloco5
from validacao import executar_validacoes



def _ler_float(mensagem, padrao, unidade=""):
    """Lê um valor positivo; Enter mantém o valor padrão do cenário."""
    while True:
        sufixo = f" {unidade}" if unidade else ""
        bruto = input(f"{mensagem} [{padrao}{sufixo}]: ").strip().replace(",", ".")
        if not bruto:
            return float(padrao)
        try:
            valor = float(bruto)
            if valor <= 0:
                print("Digite um valor positivo.")
                continue
            return valor
        except ValueError:
            print("Valor inválido. Digite um número positivo.")


def _ler_lista(mensagem, padrao, unidade=""):
    """Lê lista numérica separada por ponto e vírgula; vírgula decimal aceita."""
    atual = "; ".join(f"{x:g}" for x in padrao)
    bruto = input(f"{mensagem} [{atual}{(' '+unidade) if unidade else ''}]: ").strip()
    if not bruto:
        return list(padrao)
    try:
        valores = [float(x.strip().replace(",", ".")) for x in bruto.split(";") if x.strip()]
        if not valores or any(x <= 0 for x in valores):
            raise ValueError
        return valores
    except ValueError:
        print("Lista inválida; mantendo os valores padrão.")
        return list(padrao)


def configurar_parametros():
    """Oferece os valores do roteiro ou configuração genérica dos cinco blocos."""
    print("\nCONFIGURAÇÃO GERAL DOS EXPERIMENTOS")
    print("[1] Usar os valores-base do roteiro/enunciado")
    print("[2] Informar valores próprios para os experimentos")
    escolha = input("Escolha [1]: ").strip() or "1"
    if escolha != "2":
        print("Valores-base carregados. Hipóteses continuam identificadas como cenários.")
        return

    print("\nBLOCO 1 — Isolamento planar")
    dados.V_MOTOR_NOM = _ler_float("Tensão de referência do motor", dados.V_MOTOR_NOM, "V")
    dados.D_AR_CENARIO = _ler_float("Espessura hipotética da camada de ar", dados.D_AR_CENARIO*1e6, "µm")*1e-6
    dados.D_VERNIZ_CENARIO = _ler_float("Espessura hipotética do verniz", dados.D_VERNIZ_CENARIO*1e6, "µm")*1e-6
    dados.EPS_R_VERNIZ_CENARIO = _ler_float("Permissividade relativa adotada para o verniz", dados.EPS_R_VERNIZ_CENARIO)
    dados.E_RUP_AR = _ler_float("Campo de ruptura de referência do ar", dados.E_RUP_AR, "V/m")

    print("\nBLOCO 2 — Cabo equivalente cilíndrico (modelo idealizado)")
    dados.V_BAT_MAX = _ler_float("Tensão aplicada ao modelo do cabo", dados.V_BAT_MAX, "V")
    dados.COMPRIMENTO_CABO_CENARIO = _ler_float("Comprimento de cabo no cenário", dados.COMPRIMENTO_CABO_CENARIO, "m")
    dados.EPS_R_ISOLANTE_CENARIO = _ler_float("Permissividade relativa de cenário do isolamento", dados.EPS_R_ISOLANTE_CENARIO)
    razao = _ler_float("Razão geométrica b/a", dados.RAIO_ISOLANTE_B_CENARIO/dados.RAIO_CONDUTOR_EQ)
    dados.RAIO_ISOLANTE_B_CENARIO = dados.RAIO_CONDUTOR_EQ*razao
    dados.DV_DT_CENARIOS = _ler_lista("Taxas dV/dt", dados.DV_DT_CENARIOS, "V/s")
    dados.R_FONTE_CENARIOS = _ler_lista("Resistências de fonte", dados.R_FONTE_CENARIOS, "ohm")

    print("\nBLOCO 3 — Energia capacitiva e transiente RC")
    dados.C_EQ_CENARIOS = [x*1e-6 for x in _ler_lista("Capacitâncias hipotéticas para varredura", [x*1e6 for x in dados.C_EQ_CENARIOS], "µF")]
    dados.R_PRE_CARGA = _ler_lista("Resistências de pré-carga", dados.R_PRE_CARGA, "ohm")
    dados.V_FONTE_PRE = _ler_float("Tensão da fonte no cenário RC", dados.V_FONTE_PRE, "V")
    bruto_c = input("Capacitância do circuito RC para o gráfico (µF) [100]: ").strip().replace(",", ".")
    if bruto_c:
        try:
            valor=float(bruto_c)
            if valor>0: dados.C_REF_PRE_CARGA=valor*1e-6
        except ValueError:
            print("Valor inválido; mantendo o cenário RC padrão.")

    print("\nBLOCO 4 — Efeito ponta e ESD (cenários, não medições)")
    dados.R_EQ_CHASSI_CENARIO = _ler_float("Raio equivalente do corpo", dados.R_EQ_CHASSI_CENARIO, "m")
    dados.R_PONTA_CENARIO = _ler_float("Raio de curvatura da ponta", dados.R_PONTA_CENARIO, "m")
    dados.V_ESD_CENARIOS = __import__('numpy').array(_ler_lista("Tensões de cenário ESD", list(dados.V_ESD_CENARIOS), "V"))

    print("\nBLOCO 5 — Gaiola de Faraday proposta")
    dados.W_ABERTURA_CENARIO = _ler_float("Altura da abertura lateral no modelo", dados.W_ABERTURA_CENARIO, "m")
    print("\nConfiguração personalizada carregada.")
    print("ATENÇÃO: fita isolante preta, fenolite e capacitores BTS7960 não recebem propriedades inventadas.")
    print("Os valores informados pelo usuário são parâmetros do modelo, não medições automáticas do robô.")

def main():
    print("=" * 70)
    print("PROJETO ELETROSTÁTICA — ROBÔ VON BONAPARTE")
    print("Equipe Los Hermanos — Engenharia de Robôs — UFPB")
    print("=" * 70)

    configurar_parametros()
    dados.resumo_parametros()

    resultados = {}
    resultados["bloco1"] = run_bloco1()
    resultados["bloco2"] = run_bloco2()
    resultados["bloco3"] = run_bloco3()
    resultados["bloco4"] = run_bloco4()
    resultados["bloco5"] = run_bloco5()

    print("\nVALIDAÇÃO ANALÍTICO-NUMÉRICA")
    tabela_validacao = executar_validacoes(resultados)
    print(tabela_validacao.to_string(index=False))
    print("CSV salvo em: CODIGO/resultados/validacao_analitico_numerica.csv")

    print("\n" + "=" * 70)
    print("EXECUÇÃO CONCLUÍDA")
    print("Gráficos salvos em: CODIGO/resultados/graficos/")
    print("=" * 70)
    print("\nLembrete: valores marcados como E/D em dados_experimento.py")
    print("devem ser confirmados experimentalmente (paquímetro, capacitores).")
    return resultados


if __name__ == "__main__":
    main()
