# Apresentação do projeto

## Consequências da privatização da Eletrobras para o consumidor

**Projeto A3 — Unidade Curricular:** Análise de Dados e Big Data  
**Curso/área:** Tecnologia da Informação  
**Abrangência:** Brasil  
**Período analisado:** janeiro de 2017 a dezembro de 2025

## Contextualização

A energia elétrica é um serviço essencial e seu custo para as famílias depende de fatores como geração, transmissão, distribuição, encargos setoriais, tributos, regras tarifárias, condições hidrológicas e padrões de consumo. A privatização da Eletrobras, efetivada por meio da capitalização em junho de 2022, motivou a investigação de indicadores públicos do setor elétrico relacionados ao consumidor.

A Eletrobras atua principalmente nos segmentos de geração e transmissão. As tarifas de aplicação examinadas neste projeto são valores homologados para as distribuidoras pela ANEEL. Portanto, elas caracterizam parte do ambiente tarifário, mas não são preços definidos diretamente pela Eletrobras e não representam, isoladamente, o valor final da conta de luz.

## Problema de pesquisa

Como evoluíram, entre 2017 e 2025, os indicadores públicos relacionados ao custo tarifário, à inflação, ao consumo residencial e à continuidade do fornecimento de energia elétrica no Brasil, e quais diferenças descritivas são observadas entre os períodos anterior, de transição e posterior à privatização da Eletrobras?

## Objetivo geral

Integrar e analisar dados públicos do setor elétrico brasileiro para descrever a evolução de indicadores relevantes ao consumidor e avaliar diferenças entre as fases anterior, de transição e posterior à privatização da Eletrobras, respeitando a cobertura e a metodologia de cada fonte.

## Objetivos específicos

- Executar um fluxo ETL para importar, limpar, padronizar, integrar e documentar bases da ANEEL, EPE e IBGE.
- Construir séries mensais e anuais de TUSD, TE, tarifa total nominal e real, inflação, consumo residencial, DEC e FEC.
- Validar cobertura temporal e geográfica, consistência das unidades, valores ausentes e registros atípicos.
- Aplicar estatística descritiva, comparação entre períodos, correlações de Pearson e Spearman, regressões segmentadas e testes de sensibilidade HAC.
- Desenvolver um dashboard interativo para exploração dos indicadores e comunicação dos resultados.

## Escopo e recortes temporais

O estudo compreende o Brasil e o período de janeiro de 2017 a dezembro de 2025, totalizando 108 meses no calendário integrado. Para a comparação temporal, foram definidas três fases:

| Fase | Período | Interpretação |
|---|---|---|
| Anterior | 2017–2021 | Período anterior ao marco de capitalização |
| Transição | 2022 | Ano tratado separadamente |
| Posterior | 2023–2025 | Período posterior ao marco |

Foram examinadas quatro dimensões: (1) componentes tarifárias TUSD e TE; (2) IPCA geral e subitem de energia elétrica residencial; (3) consumo residencial do ambiente Cativo; e (4) indicadores de continuidade DEC e FEC.

## Fontes de dados

- **ANEEL:** tarifas de aplicação das distribuidoras e indicadores coletivos de continuidade DEC/FEC.
- **EPE:** consumo mensal e número de consumidores por classe, com foco na série residencial do ambiente Cativo.
- **IBGE:** IPCA geral e variação do subitem de energia elétrica residencial.

## Produto técnico

Foi desenvolvido um dashboard interativo publicado no GitHub Pages. O painel contém filtros por ano e indicador, séries temporais, estatísticas descritivas, matrizes de correlação e boxplots por fase.

**Dashboard:** https://kupp89.github.io/dashboard-eletrobras/?versao=36  
**Repositório:** https://github.com/kupp89/dashboard-eletrobras

## Materiais complementares

- **Notebook Google Colab:** [Acessar o notebook](https://colab.research.google.com/drive/1PS2czuC2KntPG3-Ho_kUDOcRgNG2ZWCY)
- **Vídeo de apresentação:** [Assistir no YouTube](https://www.youtube.com/watch?v=lOy0CJxhVow)
- **Dashboard interativo:** https://kupp89.github.io/dashboard-eletrobras/?versao=36

## Limitações e cuidados de interpretação

Os resultados são descritivos e associativos; o estudo não identifica causalidade entre a privatização e as variações observadas. TUSD e TE não correspondem à conta final do consumidor. As médias tarifárias não são necessariamente ponderadas pelo número de unidades consumidoras. A série da EPE representa consumo residencial Cativo e não inclui automaticamente o mercado Livre. DEC e FEC são indicadores das distribuidoras e não medem diretamente a qualidade dos ativos de geração e transmissão da Eletrobras.

A etapa de análise preditiva não foi desenvolvida no escopo atual: não foram produzidas previsões futuras nem modelos treinados e avaliados com amostras de validação.
