# Análise Eletrostática do Robô Sumô VON BONAPARTE

**Equipe Los Hermanos** · Engenharia de Robôs · Centro de Informática (CI) · UFPB
**Disciplina:** Física Aplicada e Eletromagnetismo

Modelagem eletrostática e simulação computacional (Python) da arquitetura elétrica e mecânica do robô sumô autônomo VON BONAPARTE: distribuição de potencial e campo elétrico, dielétricos, energia armazenada, efeito ponta/ESD e blindagem eletrostática.

## Apresentação online

A apresentação (HTML) está em `index.html` e é publicada via GitHub Pages.

## Estrutura do repositório

```
├── index.html     Apresentação oral (usa as imagens de GRAFICOS/ e LOGOS/)
├── CODIGO/        Código-fonte em Python (simulações dos 5 blocos + validação)
├── GRAFICOS/      Gráficos gerados pelas simulações
├── RELATORIO/     Relatório técnico (LaTeX) e figuras
└── LOGOS/         Logos institucionais (UFPB e CI)
```

## Os cinco blocos

| Bloco | Tema | Módulo |
|---|---|---|
| 1 | Distribuição planar de potencial e campo (isolamento do motor, Laplace 2D) | `bloco1_isolamento_planar.py` |
| 2 | Simetria cilíndrica e Lei de Gauss (cabos) | `bloco2_simetria_cilindrica.py` |
| 3 | Energia eletrostática e pré-carga capacitiva | `bloco3_energia_capacitiva.py` |
| 4 | Efeito ponta e descarga eletrostática (ESD) | `bloco4_efeito_ponta_esd.py` |
| 5 | Blindagem eletrostática (gaiola de Faraday) | `bloco5_blindagem.py` |

Módulos de apoio: `dados_experimento.py` (parâmetros), `fisica.py` (equações analíticas), `matematica_numerica.py` (diferenças finitas), `graficos.py` (figuras) e `validacao.py` (comparação analítico × numérico).

## Como executar

Requisitos: Python 3.9+ com `numpy`, `scipy`, `matplotlib` e `pandas`.

```bash
pip install numpy scipy matplotlib pandas
cd CODIGO
python main.py
```

Os gráficos e a tabela de validação são gravados em `CODIGO/resultados/`.

## Observação sobre os dados

Parâmetros não medidos no protótipo (por exemplo, espessura do verniz dos motores e capacitância dos módulos BTS7960) são tratados como cenários hipotéticos identificados como tais no código e no relatório. Não são dados experimentais.
