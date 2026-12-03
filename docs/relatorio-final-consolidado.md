# Projeto A3 — Relatório final

## Consequências da privatização da Eletrobras para o consumidor

### Análise de indicadores do setor elétrico brasileiro (2017–2025)

**Unidade curricular:** Análise de Dados e Big Data  
**Semestre:** 2026.2  
**Curso/área:** Tecnologia da Informação  
**Área temática:** Energia  
**Local:** Salvador – Bahia  
**Ano:** 2026

**Equipe:** cinco integrantes. A identificação nominal e os números de matrícula foram omitidos nesta cópia pública do repositório.

> Esta é a versão de leitura em Markdown do relatório. Para preservar a privacidade dos integrantes, nomes completos e matrículas não são reproduzidos aqui. As figuras e diagramas incorporados ao Word/PDF não são incorporados nesta versão web; as legendas e interpretações são mantidas no texto.

## Links do projeto

- [Dashboard interativo](https://kupp89.github.io/dashboard-eletrobras/?versao=36)
- [Notebook Google Colab](https://colab.research.google.com/drive/1PS2czuC2KntPG3-Ho_kUDOcRgNG2ZWCY)
- [Vídeo de apresentação no YouTube](https://www.youtube.com/watch?v=lOy0CJxhVow)
- [Repositório GitHub](https://github.com/kupp89/dashboard-eletrobras)

## Resumo

Este relatório apresenta o desenvolvimento de um projeto de análise de dados sobre a evolução de indicadores do setor elétrico brasileiro entre 2017 e 2025, tendo como questão orientadora a investigação de possíveis reflexos da privatização da Eletrobras para o consumidor. Foram integradas bases públicas da Agência Nacional de Energia Elétrica (ANEEL), da Empresa de Pesquisa Energética (EPE) e do Instituto Brasileiro de Geografia e Estatística (IBGE), com foco em tarifas homologadas de distribuição, inflação, consumo residencial e continuidade do fornecimento. O trabalho foi estruturado em etapas de extração, transformação e carga (ETL), validação de qualidade, análise exploratória, estatística descritiva, correlações de Pearson e Spearman, regressões segmentadas com erros-padrão robustos HAC/Newey–West e desenvolvimento de dashboard interativo. A base integrada contém 108 meses. Na comparação das médias mensais de 2017–2021 com 2023–2025, a tarifa total nominal média entre distribuidoras aumentou de R$ 543,97/MWh para R$ 723,03/MWh (+32,92%). Em termos reais, a média corrigida para preços de 2020 passou de R$ 555,73/MWh para R$ 558,32/MWh (+0,47%), indicando estabilidade aproximada após o desconto da inflação. O consumo residencial cativo médio mensal da EPE aumentou 21,89%. Os indicadores DEC e FEC diminuíram na série ponderada disponível de 2020 a 2025, mas a análise identificou diferença metodológica em relação à série histórica de 2017–2019. Os resultados são descritivos e associativos e não permitem atribuir causalmente as alterações observadas à privatização. O principal resultado metodológico é a construção de uma base rastreável e de um painel que explicita a cobertura e as limitações das fontes.

Palavras-chave: Eletrobras; setor elétrico; tarifas de energia; análise de dados; ETL; dashboard.

1 APRESENTAÇÃO DO PROJETO	3

1.1 Contextualização	3

1.2 Problema de pesquisa	3

1.3 Objetivos	3

1.4 Escopo da análise	4

2 FONTES DE DADOS	5

2.1 Identificação das fontes	5

2.2 Caracterização das fontes	5

2.3 Justificativa da seleção	6

3 PROCESSO DE ETL – EXTRAÇÃO, TRANSFORMAÇÃO E CARGA	7

3.1 Visão geral do processo	7

3.2 Extração dos dados	7

3.3 Transformação e limpeza dos dados	8

3.4 Enriquecimento dos dados	8

3.5 Carga e consolidação	9

3.6 Caracterização da base final	9

3.7 Dicionário de dados	9

4 ANÁLISE EXPLORATÓRIA DE DADOS (EDA)	11

4.1 Objetivos da análise exploratória	11

4.2 Estatística descritiva	11

4.3 Visualização e distribuição dos dados	12

4.4 Identificação de padrões e tendências	13

4.5 Hipóteses investigadas	14

4.6 Novos questionamentos	14

5 ANÁLISES DIAGNÓSTICAS	15

5.1 Objetivo da análise diagnóstica	15

5.2 Investigação das possíveis causas	15

5.3 Correlações e relacionamentos	16

5.4 Investigação de causalidade	16

5.5 Síntese dos resultados diagnósticos	18

6 ANÁLISES PRESCRITIVAS E RECOMENDAÇÕES	19

6.1 Objetivo	19

6.2 Recomendações propostas	19

6.3 Priorização das recomendações	20

6.4 Benefícios esperados	20

7 DASHBOARD INTERATIVO	21

7.1 Apresentação	21

7.2 Principais insights	21

7.3 Links de acesso	21

8 STORYTELLING – VÍDEO DE APRESENTAÇÃO	22

9 CONCLUSÕES	23

9.1 Síntese dos resultados	23

9.2 Objetivos alcançados	23

9.3 Contribuições do projeto	23

9.4 Limitações	24

9.5 Trabalhos futuros	24

REFERÊNCIAS	25

APÊNDICE A – DEFINIÇÕES DOS PRINCIPAIS INDICADORES	26

APÊNDICE B – ARTEFATOS TÉCNICOS DO PROJETO	27


## 1. APRESENTAÇÃO DO PROJETO


### 1.1 Contextualização

A energia elétrica é um serviço essencial, e seu custo para as famílias depende de uma cadeia de fatores que inclui geração, transmissão, distribuição, encargos setoriais, tributos, regras tarifárias, condições hidrológicas e padrões de consumo. Nesse contexto, a privatização da Eletrobras constitui um marco institucional relevante para estudar o setor elétrico brasileiro. Entretanto, a alteração do controle societário de uma empresa do setor não significa que todos os preços e indicadores de qualidade sejam definidos diretamente por ela.

A Eletrobras atua principalmente nos segmentos de geração e transmissão. As tarifas de aplicação examinadas neste projeto são valores homologados para distribuidoras e regulamentados pela ANEEL. Portanto, os indicadores tarifários representam uma dimensão do ambiente setorial enfrentado pelo consumidor, mas não correspondem a um preço definido isoladamente pela Eletrobras nem ao valor final da conta de luz.

A capitalização da Eletrobras produziu efeitos em 17 de junho de 2022, conforme o registro institucional consultado. Por essa razão, o ano de 2022 foi tratado como período de transição, com 2017–2021 como fase anterior e 2023–2025 como fase posterior. A separação reduz a mistura entre meses anteriores e posteriores ao marco, mas não elimina a influência de outros fatores que também variaram no período [1, 2].


### 1.2 Problema de pesquisa

Pergunta central da análise: como evoluíram, entre 2017 e 2025, os indicadores públicos relacionados ao custo tarifário, à inflação, ao consumo residencial e à continuidade do fornecimento de energia elétrica no Brasil, e quais diferenças descritivas são observadas entre os períodos anterior, de transição e posterior à privatização da Eletrobras?

A investigação observa indicadores setoriais relacionados ao consumidor. Não mede diretamente a rentabilidade, os investimentos ou os custos operacionais exclusivos da Eletrobras, nem acompanha a fatura individual de uma residência.


### 1.3 Objetivos

Objetivo geral

Integrar e analisar dados públicos do setor elétrico brasileiro para descrever a evolução de indicadores relevantes ao consumidor no período de 2017 a 2025 e avaliar diferenças entre as fases anterior, de transição e posterior à privatização da Eletrobras, respeitando a cobertura e a metodologia de cada fonte.

Objetivos específicos

- Executar um fluxo ETL para importar, limpar, padronizar, integrar e documentar bases da ANEEL, EPE e IBGE.

- Construir séries mensais e anuais de TUSD, TE, tarifa total nominal e real, inflação, consumo residencial, DEC e FEC.

- Validar cobertura temporal e geográfica, consistência de unidades, valores ausentes e registros atípicos.

- Aplicar estatística descritiva, comparação de períodos, correlações de Pearson e Spearman, regressões segmentadas e testes de sensibilidade HAC.

- Desenvolver um dashboard interativo para exploração dos indicadores e comunicação dos resultados.


### 1.4 Escopo da análise

O estudo compreende o território brasileiro e o período de janeiro de 2017 a dezembro de 2025, totalizando 108 meses no calendário integrado. A unidade de análise varia conforme a fonte: distribuidora e modalidade tarifária para as tarifas; mês e agregação nacional para o consumo EPE; conjunto de unidades consumidoras e mês para DEC/FEC; e mês de referência para o IPCA.

Os fenômenos examinados são: (i) evolução das componentes tarifárias TUSD e TE e da soma entre elas; (ii) inflação geral e variação mensal do subitem de energia elétrica residencial; (iii) consumo residencial cativo; e (iv) continuidade do fornecimento por meio de DEC e FEC. Os resultados interessam a consumidores, estudantes, pesquisadores, órgãos reguladores, gestores públicos e agentes do setor elétrico.

As principais limitações envolvem a ausência de identificação causal, o uso de médias entre distribuidoras sem ponderação por consumidores para parte das tarifas, a cobertura da série residencial cativa da EPE e a diferença metodológica entre os indicadores DEC/FEC de 2017–2019 e 2020–2025.


## 2. FONTES DE DADOS


### 2.1 Identificação das fontes

Foram utilizadas quatro famílias de dados públicas, provenientes de três instituições principais. A ANEEL forneceu as tarifas de aplicação e os indicadores coletivos de continuidade; a EPE forneceu consumo e número de consumidores; e o IBGE forneceu o IPCA e o subitem de energia elétrica residencial [3–7].

Quadro 1 – Fontes públicas utilizadas no projeto

| Fonte | Dados obtidos | Recorte e utilização |
| --- | --- | --- |
| ANEEL – tarifas de aplicação [3] | TE e TUSD homologadas, datas de vigência, distribuidora, CNPJ, classe, subgrupo, modalidade e unidade. | 2017–2025; seleção residencial principal; agregações por distribuidora, mês e ano. |
| ANEEL – continuidade [4] | Indicadores coletivos DEC e FEC e informações associadas à apuração. | 2017–2019: série histórica simples; 2020–2025: painel ponderado por NumCon. |
| EPE – consumo mensal [5, 6] | Consumo e número de consumidores por classe, UF, região, sistema e ambiente de contratação. | 2017–2025; série nacional residencial do ambiente Cativo. |
| IBGE – IPCA [7] | Variação mensal do IPCA geral e do subitem energia elétrica residencial. | 2017–2025; análise da inflação e deflação das tarifas. |

> Fonte: elaboração própria com base nos dados abertos da ANEEL, EPE e IBGE [3–7].


### 2.2 Caracterização das fontes

A ANEEL é a agência reguladora federal do setor elétrico e disponibiliza dados de tarifas homologadas e de continuidade do fornecimento. A base tarifária foi obtida em formato tabular CSV, com datas de vigência e valores numéricos em colunas próprias. A base histórica de continuidade 2010–2019 foi lida em Parquet, enquanto os indicadores de 2020–2025 foram trabalhados a partir do conjunto mais recente utilizado no notebook [3, 4].

A EPE disponibiliza dados mensais de consumo e número de consumidores por classe e recortes geográficos. No projeto, foi utilizada a aba “CONSUMO E NUMCONS SAM UF”, em planilha Excel. O dicionário de dados foi consultado para interpretar as dimensões geográficas e o ambiente de contratação [5, 6].

O IBGE disponibiliza os dados do IPCA, incluindo o índice geral e o subitem de energia elétrica residencial. A série mensal foi compatibilizada ao calendário do projeto. A variação mensal do subitem de energia elétrica residencial é uma taxa percentual, não o nível do preço em R$/MWh nem o valor da conta de luz [7].


### 2.3 Justificativa da seleção

A seleção permite observar dimensões complementares do serviço de energia elétrica: preços regulados de aplicação, inflação ao consumidor, consumo residencial e qualidade da continuidade do fornecimento. A combinação das fontes amplia a descrição do contexto setorial. A integração também exige cautela, pois as bases possuem unidades de análise, períodos de cobertura e metodologias diferentes; essas diferenças foram documentadas no ETL e nas análises.

A escolha de fontes institucionais oficiais favorece a rastreabilidade e a possibilidade de reprodução do estudo. A ANEEL fornece os valores tarifários homologados e os indicadores de continuidade; a EPE contribui com informações físicas de consumo e unidades consumidoras; e o IBGE fornece a variação de preços necessária para distinguir evolução nominal de evolução real. A frequência mensal das séries permite construir um calendário comum para a análise de 2017 a 2025, preservando, contudo, as lacunas e diferenças de universo de cada instituição.

Essas fontes foram selecionadas para descrever o ambiente setorial relacionado ao consumidor, e não para mensurar isoladamente o desempenho econômico da Eletrobras. A tarifa de aplicação, o consumo residencial e a continuidade do fornecimento são dimensões relevantes, mas têm determinantes próprios e não equivalem a medidas diretas de custo ou de qualidade dos ativos de geração e transmissão da companhia.


## 3. PROCESSO DE ETL – EXTRAÇÃO, TRANSFORMAÇÃO E CARGA


### 3.1 Visão geral do processo

O processo de ETL foi realizado no Google Colab, com armazenamento de arquivos brutos e tratados no Google Drive. O fluxo contemplou aquisição dos dados, inspeção das estruturas, padronização de tipos e categorias, validação temporal e geográfica, criação de variáveis derivadas, integração em calendário mensal e exportação de tabelas para análise e visualização.

Figura 1 – Fluxo de extração, transformação e carga dos dados

> [Figura/diagrama incorporado na versão Word/PDF; não reproduzido nesta versão web.]

> Fonte: elaboração própria com base no processo ETL implementado no Google Colab.


### 3.2 Extração dos dados

| Fonte | Método de extração | Ferramenta / formato original |
| --- | --- | --- |
| ANEEL – tarifas | Download do conjunto de dados públicos e leitura local. | Google Colab / CSV. |
| ANEEL – DEC/FEC | Download dos arquivos históricos e dos conjuntos do período recente. | Google Colab / Parquet e tabelas estruturadas. |
| EPE | Download e leitura da planilha de consumo mensal. | Google Colab / Excel (XLSX). |
| IBGE – IPCA | Obtenção da série mensal pública e leitura dos valores por mês de referência. | Google Colab / tabela estruturada. |

> Fonte: elaboração própria; fontes institucionais referenciadas em [3–7].

A base bruta de tarifas da ANEEL inspecionada no fluxo possuía 303.922 registros e 17 colunas, incluindo identificadores da distribuidora, CNPJ, datas de início e fim de vigência, classe, subgrupo, modalidade, posto tarifário, unidade e valores VlrTUSD e VlrTE. O arquivo histórico de continuidade 2010–2019 possuía aproximadamente 92,94 MB em Parquet, e a planilha de consumo EPE aproximadamente 13,28 MB.

Durante a coleta, ocorreram falhas de conexão e tempos excedidos no acesso automatizado ao portal da ANEEL. Para a série histórica de continuidade, foi necessário realizar download manual do arquivo oficial e retomar a validação a partir do arquivo local.


### 3.3 Transformação e limpeza dos dados

Quadro 2 – Operações de tratamento e validação

| Operação | Descrição realizada | Justificativa |
| --- | --- | --- |
| Padronização temporal | Conversão dos campos de vigência e dos meses de referência para tipos temporais; formação do calendário de 108 meses. | Permitir agregação e integração por mês. |
| Conversão numérica | Tratamento de valores tarifários com vírgula decimal antes da conversão numérica. | Evitar que valores válidos fossem convertidos em NaN. |
| Seleção tarifária | Seleção da categoria residencial principal e separação de registros SCEE em tabela própria. | Evitar mistura de modalidades e grupos não comparáveis. |
| Unidades e categorias | Inspeção de classe, subgrupo, modalidade, posto tarifário e unidade; registros de demanda não foram tratados como tarifa de energia em R$/MWh. | Manter consistência de conceito e unidade. |
| Chaves de integração | Uso de CNPJ/identificador de agente, mês e ano na consolidação por distribuidora. | Rastrear os registros e evitar agregações incompatíveis. |
| Valores ausentes e negativos | Ausências de cobertura foram preservadas como nulos. Dois registros negativos da EPE foram mantidos e documentados. | Evitar preenchimento arbitrário e preservar rastreabilidade. |
| Exportação | Padronização do tipo da coluna Valor no diagnóstico geográfico EPE e separação das rotinas CSV e Parquet. | Evitar que uma falha de tipo interrompesse toda a exportação. |

> Fonte: elaboração própria a partir dos registros de execução e auditoria do ETL.

Na EPE, foram identificados dois registros de consumo negativo, cuja soma foi −1.060,271 MWh. O sinal original foi preservado e a ocorrência documentada, sem correção arbitrária ou exclusão sem justificativa da fonte. A validação geográfica utilizou a soma das 27 UFs, somando os sistemas dentro de cada UF e evitando somar novamente as regiões, o que causaria dupla contagem.


### 3.4 Enriquecimento dos dados

Quadro 3 – Variáveis derivadas no processo de enriquecimento

| Nova variável | Método de criação | Variáveis de origem e objetivo |
| --- | --- | --- |
| Tarifa total nominal | Soma de TUSD + TE em registros e agregações comparáveis. | VlrTUSD e VlrTE; representar as duas componentes de aplicação em um indicador total. |
| Tarifa total real | Deflação da tarifa nominal por índice IPCA, com base de preços definida. | Tarifa nominal e IPCA; separar variação nominal de variação real. |
| Índices de preços | Encadeamento da variação mensal em índice com base dezembro/2019 = 100. | IPCA geral e energia residencial; facilitar comparação da evolução dos preços. |
| Consumo por unidade consumidora | Consumo mensal residencial dividido pelo número agregado de unidades consumidoras. | Consumo EPE e NumCons; obter razão agregada mensal. |
| Período analítico | Classificação dos meses em pré-marco, transição e pós-marco. | Ano de referência; comparar 2017–2021, 2022 e 2023–2025. |
| Variações temporais | Primeiras diferenças mensais e variações interanuais (YoY). | Séries originais; analisar mudanças, crescimento e correlações em transformações. |

> Fonte: elaboração própria. A tarifa real mensal utiliza base média de 2020; a série anual utiliza base 2017.


### 3.5 Carga e consolidação

As bases transformadas foram armazenadas em tabelas CSV e Parquet no Google Drive. A série integrada mensal foi consolidada em um calendário de 108 meses e acompanhada por tabelas auxiliares de estatística descritiva, cobertura, comparações por fase, correlações, regressões e auditorias. O JSON final foi gerado pelo exportador do Colab para alimentação do dashboard. As ausências de cada fonte foram mantidas como nulos, em vez de serem preenchidas com zero.

Na integração da EPE, a série nacional foi validada com as 27 UFs, cinco regiões e cinco sistemas identificados. A soma geográfica considerou as UFs como unidade de consolidação nacional; as regiões não foram somadas novamente. A série final foi identificada como consumo residencial Cativo, não incluindo automaticamente o mercado Livre.


### 3.6 Caracterização da base final

| Característica | Resultado | Observação |
| --- | --- | --- |
| Fontes institucionais | 3 instituições principais; 4 famílias de dados. | ANEEL (tarifas e continuidade), EPE e IBGE. |
| Calendário integrado | 108 registros mensais. | Janeiro/2017 a dezembro/2025. |
| Tabela mensal | 108 linhas e 54 variáveis. | Série integrada, indicadores originais e derivados. |
| Tabelas analíticas no JSON | 19 tabelas. | Incluem séries mensais, resumos, cobertura, correlações e regressões. |
| Período abrangido | 2017–2025. | Cobertura efetiva varia de acordo com a fonte. |
| Formatos de armazenamento | CSV, Parquet e JSON. | JSON utilizado pelo dashboard web. |


### 3.7 Dicionário de dados

Quadro 4 – Dicionário resumido das principais variáveis

| Variável | Tipo / unidade | Descrição operacional |
| --- | --- | --- |
| Data_ref / Ano / Mes | Data; inteiro; inteiro | Referência temporal mensal e seus componentes. |
| TUSD_media_distribuidoras | Numérico; R$/MWh | Média mensal da Tarifa de Uso do Sistema de Distribuição. |
| TE_media_distribuidoras | Numérico; R$/MWh | Média mensal da Tarifa de Energia. |
| Tarifa_total_media_distribuidoras | Numérico; R$/MWh | Soma de TUSD e TE em agregações comparáveis. |
| Tarifa_total_real_base2020 | Numérico; R$/MWh a preços de 2020 | Tarifa total corrigida pelo IPCA. |
| IPCA_geral | Numérico; % ao mês | Variação percentual mensal do índice geral de preços. |
| Energia_eletrica_residencial | Numérico; % ao mês | Variação mensal do subitem energia elétrica residencial no IPCA. |
| EPE_Consumo_residencial_MWh | Numérico; MWh/mês | Consumo residencial nacional do ambiente Cativo. |
| EPE_MWh_por_unidade_consumidora | Numérico; MWh/UC/mês | Razão entre consumo cativo agregado e unidades consumidoras. |
| DEC / FEC | Numérico; horas/UC/mês e interrupções/UC/mês | Indicadores de duração e frequência de interrupções; séries com metodologias distintas. |

> Fonte: dicionário resumido elaborado a partir das colunas da tabela mensal e dos metadados do JSON.

> O dicionário apresentado é resumido e destaca os campos empregados diretamente nos indicadores e nas visualizações. A tabela mensal também conserva chaves temporais, medidas de cobertura, sinalizadores de disponibilidade, classificações do período analítico, informações de consumidores e variáveis auxiliares de auditoria. A base integrada disponibiliza 54 colunas mensais; nem todas são usadas como indicadores de resultado, mas as variáveis auxiliares permitem documentar o processo de integração e verificar a cobertura das fontes.


## 4. ANÁLISE EXPLORATÓRIA DE DADOS (EDA)


### 4.1 Objetivos da análise exploratória

A EDA buscou compreender a evolução temporal e a distribuição das tarifas, da inflação, do consumo residencial e dos indicadores de continuidade. Foram examinadas a cobertura de cada variável, a presença de dados ausentes, medidas de tendência central e dispersão, mudanças entre períodos e relações entre séries. Também foram analisadas as limitações de interpretação associadas a unidades, agregações e mudanças de metodologia.


### 4.2 Estatística descritiva

Foram calculados número de observações válidas, média, mediana, desvio-padrão, mínimo, máximo e quantis. A tabela a seguir resume as variáveis principais no período completo, respeitando a quantidade de observações válidas. Para DEC e FEC, a estatística descritiva mensal é apresentada apenas para a cobertura ponderada de 2020–2025.

Tabela 1 – Estatísticas descritivas selecionadas, 2017–2025

| Variável | N | Média | Mediana | Mínimo | Máximo | Desvio-padrão |
| --- | --- | --- | --- | --- | --- | --- |
| TUSD média (R$/MWh) | 108 | 386,49 | 381,39 | 286,74 | 524,77 | 67,47 |
| TE média (R$/MWh) | 108 | 228,60 | 228,58 | 144,00 | 267,93 | 28,06 |
| Tarifa total nominal (R$/MWh) | 108 | 615,09 | 604,33 | 443,27 | 786,30 | 92,57 |
| Tarifa total real – base 2020 (R$/MWh) | 108 | 555,57 | 561,63 | 494,69 | 583,01 | 19,71 |
| IPCA geral (% ao mês) | 108 | 0,408 | 0,345 | −0,680 | 1,620 | 0,395 |
| Consumo residencial EPE Cativo (MWh/mês) | 108 | 12.840.469 | 12.567.525 | 10.428.345 | 16.496.707 | 1.446.552 |
| Consumo por UC (MWh/UC/mês) | 108 | 0,1680 | 0,1667 | 0,1487 | 0,1990 | 0,0113 |
| DEC ponderado (h/UC/mês) | 72 | 0,861 | 0,840 | 0,632 | 1,179 | 0,140 |
| FEC ponderado (interrupções/UC/mês) | 72 | 0,431 | 0,429 | 0,326 | 0,567 | 0,060 |

> Fonte: elaboração própria com base nas tabelas integradas do projeto. DEC e FEC mensais cobrem 2020–2025; unidades seguem a série mensal integrada. Os indicadores anuais oficiais são apresentados separadamente na Tabela 3.

A tarifa nominal apresenta dispersão maior que a tarifa real, o que é compatível com o efeito acumulado da inflação ao longo do período. A média nominal superior à mediana indica que os valores mais altos dos anos recentes deslocam a média para cima. O consumo residencial Cativo também apresenta crescimento temporal, mas sua evolução pode refletir variação no número de unidades consumidoras e condições econômicas e climáticas.


### 4.3 Visualização e distribuição dos dados

Os gráficos temporais apoiam a leitura da tendência nominal e real das tarifas e da evolução anual dos indicadores DEC/FEC. Os boxplots disponíveis no dashboard sintetizam a distribuição mensal por fase analítica, com mediana, quartis, bigodes e observações atípicas. As matrizes de correlação do dashboard são apresentadas separadamente na seção 5.3.

Figura 2 – Tarifa residencial média anual, nominal e real (base 2017)

> [Figura/diagrama incorporado na versão Word/PDF; não reproduzido nesta versão web.]

> Fonte: elaboração do projeto a partir das tarifas da ANEEL e do IPCA/IBGE [3, 7].

A Figura 2 mostra aumento nominal de R$ 466,48/MWh em 2017 para R$ 745,65/MWh em 2025. A série real, expressa a preços de 2017, apresenta variação bem menor, passando de R$ 466,48/MWh para R$ 495,17/MWh. Assim, a leitura apenas da série nominal poderia superestimar a variação do poder de compra associado à tarifa homologada.

Figura 3 – DEC anual agregado, 2020–2025

> [Figura/diagrama incorporado na versão Word/PDF; não reproduzido nesta versão web.]

> Fonte: ANEEL; elaboração do projeto [4].

Na série anual ponderada de 2020 a 2025, o DEC diminuiu de 11,586 para 9,439 horas por unidade consumidora. A trajetória indica redução da duração equivalente das interrupções no painel observado, sem implicar atribuição causal à privatização.

Figura 4 – FEC anual agregado, 2020–2025

> [Figura/diagrama incorporado na versão Word/PDF; não reproduzido nesta versão web.]

> Fonte: ANEEL; elaboração do projeto [4].

Na mesma série, o FEC caiu de 6,101 para 4,728 interrupções por unidade consumidora. O resultado descreve a evolução do indicador de frequência na base e no intervalo cobertos.


### 4.4 Identificação de padrões e tendências

O principal padrão tarifário é a diferença entre as trajetórias nominal e real. A tarifa nominal anual cresce de forma contínua entre 2017 e 2025; em termos reais, o aumento é mais moderado e apresenta oscilações, com valores mais altos em 2020 e redução após esse ano. Nas médias mensais por fase, a tarifa real fica próxima entre os períodos anterior e posterior, enquanto a nominal aumenta.

O consumo residencial Cativo médio mensal cresce entre as fases 2017–2021 e 2023–2025. Parte dessa mudança pode estar associada ao aumento do número de unidades consumidoras, além de fatores climáticos, econômicos e comportamentais. A razão MWh por unidade consumidora também aumenta, mas não representa o consumo de uma residência específica.

Os indicadores anuais de DEC e FEC mostram queda entre 2020 e 2025. A série histórica de 2017–2019 utiliza média simples sem ponderação por NumCon; por isso, não foi conectada à série ponderada de 2020–2025 como se ambas tivessem metodologia uniforme.


### 4.5 Hipóteses investigadas

Quadro 5 – Hipóteses e evidências exploratórias

| Hipótese | Evidências encontradas | Resultado |
| --- | --- | --- |
| H1 – A tarifa total nominal média foi maior em 2023–2025 do que em 2017–2021. | Médias mensais de R$ 543,97/MWh e R$ 723,03/MWh, respectivamente (+32,92%). | Compatível com os dados; não comprova causalidade. |
| H2 – A tarifa total real apresentou aumento proporcional semelhante ao nominal. | Médias reais de R$ 555,73/MWh e R$ 558,32/MWh (+0,47%) na base de 2020. | Não corroborada na magnitude nominal; estabilidade real aproximada. |
| H3 – O consumo residencial Cativo aumentou na fase posterior. | Média de 11,88 milhões para 14,48 milhões de MWh/mês (+21,89%). | Compatível com a série; causas não isoladas. |
| H4 – Os indicadores de continuidade melhoraram entre 2020 e 2025. | DEC: 11,586 para 9,439 (−18,53%); FEC: 6,101 para 4,728 (−22,50%). | Compatível com a série ponderada; não atribuir à privatização. |

> Fonte: elaboração própria a partir das séries e tabelas do projeto.


### 4.6 Novos questionamentos

- Como se altera a trajetória tarifária quando as médias entre distribuidoras são ponderadas pelo número de unidades consumidoras?

- Qual parcela da variação nominal pode ser associada a tributos, encargos, bandeiras tarifárias, custo de energia e componentes de transmissão e distribuição?

- Quais estados ou áreas de concessão apresentam trajetórias distintas de tarifa e continuidade?

- Como incorporar o mercado Livre à série de consumo residencial, sem misturar universos com coberturas diferentes?

- Quais medidas representam exposição direta de consumidores ou distribuidoras a ativos e contratos da Eletrobras?


## 5. ANÁLISES DIAGNÓSTICAS


### 5.1 Objetivo da análise diagnóstica

A etapa diagnóstica aprofundou a interpretação dos padrões identificados na EDA. O foco foi examinar possíveis explicações para as diferenças entre valores nominais e reais das tarifas, a elevação do consumo residencial Cativo, a evolução dos indicadores de continuidade e as relações estatísticas entre variáveis. A investigação diferencia evidências estatísticas de hipóteses explicativas que não puderam ser comprovadas com as bases disponíveis.


### 5.2 Investigação das possíveis causas

Investigação 1 – Crescimento nominal e estabilidade aproximada da tarifa real

A tarifa nominal total inclui as componentes TUSD e TE e é influenciada por decisões regulatórias e por diversos componentes de custo. A correção pelo IPCA reduz o efeito da inflação geral sobre a comparação temporal. Entre as fases 2017–2021 e 2023–2025, a média nominal aumenta 32,92%, enquanto a média real na base 2020 varia apenas +0,47%. O resultado indica que o aumento nominal não corresponde a um aumento real de igual magnitude.

Investigação 2 – Evolução do consumo residencial

O consumo residencial Cativo médio mensal aumentou 21,89% entre as fases pré e pós-marco. A razão agregada entre consumo e unidades consumidoras aumentou 8,39%. Essas variações podem refletir expansão da base de consumidores, renda, atividade econômica, clima, hábitos e eficiência energética. As bases utilizadas não permitem decompor essas contribuições.

Investigação 3 – Continuidade do fornecimento

No painel ponderado de 2020–2025, o DEC anual diminuiu 18,53% e o FEC anual diminuiu 22,50%. A redução descreve evolução favorável dos indicadores reportados pela ANEEL no período. Não demonstra que a mudança de controle da Eletrobras tenha causado a melhoria, sobretudo porque DEC e FEC são indicadores de distribuição e dependem das empresas distribuidoras, das redes e das condições operacionais locais.

Tabela 2 – Indicadores anuais de continuidade, 2020–2025

| Ano | Conjuntos | DEC (h/UC) | FEC (interrupções/UC) |
| --- | --- | --- | --- |
| 2020 | 3.128 | 11,586 | 6,101 |
| 2021 | 3.115 | 11,838 | 6,038 |
| 2022 | 3.112 | 11,223 | 5,496 |
| 2023 | 3.116 | 10,458 | 5,180 |
| 2024 | 3.132 | 10,282 | 4,915 |
| 2025 | 3.016 | 9,439 | 4,728 |

> Fonte: ANEEL; elaboração do projeto [4].


### 5.3 Correlações e relacionamentos

Foram calculadas correlações de Pearson e Spearman em três transformações: níveis, primeiras diferenças mensais e variações interanuais (YoY). Pearson mede associação linear; Spearman avalia associação monotônica com base nos postos. O número de pares varia conforme a cobertura conjunta das duas variáveis.

Tabela 3 – Exemplos de associações nas matrizes de correlação

| Transformação | Par de variáveis | Pearson | Spearman | N pares |
| --- | --- | --- | --- | --- |
| Níveis | Tarifa nominal × índice IPCA geral | 0,978 | 0,998 | 108 |
| Níveis | DEC × FEC | 0,923 | 0,920 | 72 |
| Níveis | Consumo EPE × MWh/UC | 0,900 | 0,874 | 108 |
| 1ª diferença | Consumo EPE × MWh/UC | 0,997 | 0,996 | 107 |
| 1ª diferença | Tarifa nominal × tarifa real | 0,885 | 0,828 | 107 |
| YoY | Consumo EPE × MWh/UC | 0,989 | 0,985 | 96 |
| YoY | DEC × FEC | 0,691 | 0,659 | 60 |

> Fonte: tabelas de correlação exportadas pelo notebook. YoY corresponde à variação interanual.

As associações elevadas em níveis podem ser influenciadas por tendências temporais comuns. A correlação entre consumo EPE e MWh por unidade consumidora deve ser interpretada com cautela, pois as variáveis são matematicamente relacionadas. As correlações em diferenças e YoY ajudam a reduzir parte da influência de tendências comuns, mas também não demonstram relação causal.


### 5.4 Investigação de causalidade

O projeto não realizou uma identificação causal conclusiva. Foram estimadas regressões segmentadas com erros HAC/Newey–West para examinar mudanças de nível e inclinação após 2023, mantendo 2022 como período de transição. A especificação mensal principal utilizou 12 defasagens HAC, com análise de sensibilidade para estruturas alternativas. A correção HAC procura acomodar heterocedasticidade e autocorrelação dos resíduos, mas não corrige variáveis omitidas, endogeneidade ou ausência de grupo de controle.

A especificação pode ser representada por: Yₜ = β₀ + β₁·tempoₜ + β₂·D₂₀₂₂ + β₃·Dₚₒₛ₂₀₂₃ + β₄·tendênciaₚₒₛ₂₀₂₃ + εₜ. O coeficiente de nível representa a diferença de patamar após 2023, condicionada à tendência especificada; a mudança de inclinação representa alteração na taxa de evolução mensal. Nenhum desses coeficientes, isoladamente, mede o efeito causal da privatização.

Tabela 4 – Coeficientes selecionados das regressões segmentadas com erros HAC

| Variável / modelo | N | Mudança de nível pós-2023 | p HAC nível | Mudança de inclinação/mês | p HAC inclinação |
| --- | --- | --- | --- | --- | --- |
| Tarifa total nominal – média geral | 108 | +23,604 R$/MWh | <0,001 | −0,898 R$/MWh | <0,001 |
| Tarifa total real – média geral | 108 | −26,190 R$/MWh | 0,105 | −1,515 R$/MWh | <0,001 |
| Tarifa real – painel fixo | 108 | −35,351 R$/MWh | 0,215 | −2,666 R$/MWh | <0,001 |
| Consumo residencial EPE | 108 | +454.678 MWh | 0,120 | +20.703 MWh/mês | 0,098 |
| MWh por unidade consumidora | 108 | +0,00118 MWh/UC | 0,752 | +0,000139 MWh/UC/mês | 0,368 |
| DEC ponderado | 72 | −0,0763 | 0,078 | −0,00247/mês | 0,196 |
| FEC ponderado | 72 | −0,0347 | 0,006 | −0,000178/mês | 0,734 |

> Fonte: tabela resultados_modelo_hac exportada pelo notebook; especificação mensal principal com 12 defasagens HAC. Os p-valores foram arredondados a três casas decimais; valores inferiores a 0,001 são apresentados como <0,001.

A tarifa total nominal apresentou mudança de nível positiva e estatisticamente significativa, acompanhada de mudança negativa da inclinação mensal. A leitura conjunta é compatível com patamar superior ao previsto pela tendência anterior e desaceleração posterior do ritmo de crescimento nominal; não indica queda nominal da tarifa. Para a tarifa real, a mudança de nível não foi significativa a 5% na especificação principal, mas a mudança de inclinação foi negativa e significativa. No painel tarifário fixo, a mudança de nível também não foi significativa, enquanto a mudança de inclinação foi negativa e significativa.

Na análise de sensibilidade, a mudança de nível e a mudança de inclinação da tarifa nominal permaneceram significativas nas quatro estruturas de defasagem avaliadas. Para a tarifa real, a mudança de inclinação permaneceu significativa, mas a mudança de nível não foi significativa em todas as especificações. O resultado de nível do FEC variou entre p = 0,0147 e p = 0,0604, indicando sensibilidade à escolha das defasagens. As variáveis de consumo EPE e DEC não apresentaram efeitos robustos a 5% nas especificações examinadas.

> A significância estatística de um coeficiente em série temporal não identifica, por si só, o efeito da privatização. Mudanças pós-2023 podem incorporar choques macroeconômicos, regulatórios e setoriais simultâneos, além de tendências preexistentes.


### 5.5 Síntese dos resultados diagnósticos

As evidências indicam aumento das tarifas nominais, relativa estabilidade das médias reais entre as fases, elevação do consumo residencial Cativo e redução dos indicadores anuais DEC/FEC na série ponderada de 2020–2025. As correlações e regressões ajudam a caracterizar associações e mudanças temporais. Contudo, o estudo não isolou o efeito da privatização de fatores como inflação, encargos, tributos, hidrologia, custos de geração e transmissão, mudanças regulatórias, expansão do mercado e condições locais de distribuição.

Na comparação das médias mensais, a tarifa total nominal passou de R$ 543,97/MWh em 2017–2021 para R$ 723,03/MWh em 2023–2025, aumento de 32,92%. A média real, expressa a preços de 2020, variou apenas 0,47%. Na regressão segmentada da tarifa nominal, a mudança de nível pós-2023 foi de +R$ 23,60/MWh (p = 0,00085), enquanto a mudança de inclinação foi de −R$ 0,898/MWh por mês (p = 0,00029). A combinação é compatível com um patamar nominal superior e desaceleração do ritmo de crescimento, não com redução nominal da tarifa.

Para a tarifa real média geral, a mudança de nível não foi estatisticamente significativa a 5% (p = 0,10525), embora a mudança de inclinação tenha sido negativa e significativa (−R$ 1,515/MWh por mês; p = 0,00026). No painel tarifário fixo, a mudança de nível também não foi significativa (p = 0,21471), enquanto a mudança de inclinação foi negativa e significativa (−R$ 2,666/MWh por mês; p = 0,00054).

Na série anual ponderada de 2020 a 2025, o DEC diminuiu 18,53% e o FEC diminuiu 22,50%. Na regressão, a mudança de nível do FEC foi estatisticamente significativa na especificação principal (p = 0,00568), mas sua mudança de inclinação não foi significativa; o resultado do nível apresentou sensibilidade à escolha das defasagens HAC. O DEC não apresentou evidência robusta de mudança de nível ou inclinação. Além disso, os dados históricos de 2017–2019 utilizam média simples sem ponderação por NumCon e não devem ser comparados como se formassem uma série metodologicamente homogênea com 2020–2025.


## 6. ANÁLISES PRESCRITIVAS E RECOMENDAÇÕES


### 6.1 Objetivo

As recomendações derivam das limitações identificadas e dos resultados descritivos. O objetivo é melhorar a qualidade da informação disponível ao consumidor, a comparabilidade dos indicadores e a capacidade de futuras avaliações sobre mudanças institucionais no setor elétrico.


### 6.2 Recomendações propostas

Recomendação 1 – Ampliar a representatividade das médias tarifárias

- Problema identificado: as médias tarifárias utilizadas não são ponderadas pelo número de unidades consumidoras e a composição das distribuidoras varia ao longo do tempo.

- Evidências utilizadas: diferença entre a média geral das distribuidoras e o painel tarifário fixo; cobertura mensal variável na base tarifária.

- Ação recomendada: disponibilizar e calcular, em paralelo, médias simples e médias ponderadas por unidades consumidoras, com regras de cobertura e composição transparentes.

- Resultado esperado: medidas mais próximas da exposição agregada dos consumidores e maior transparência sobre a representatividade da tarifa média.

- Público responsável: ANEEL, pesquisadores e equipes de análise de dados do setor.

- Indicador de acompanhamento: cobertura de distribuidoras e unidades consumidoras, diferença entre médias simples e ponderadas e estabilidade do painel.

Recomendação 2 – Aprofundar a avaliação de mudanças regulatórias e institucionais

- Problema identificado: o desenho observacional não separa os efeitos da privatização de outros fatores simultâneos.

- Evidências utilizadas: regressões segmentadas, sensibilidade HAC e diferenças entre resultados nominais e reais.

- Ação recomendada: incorporar variáveis de bandeiras tarifárias, tributos, encargos, custo de compra de energia, hidrologia, PLD, câmbio e componentes regulatórios; quando houver dados adequados, adotar grupos de comparação e testar tendências paralelas.

- Resultado esperado: estimativas mais robustas e maior capacidade de distinguir tendências setoriais de mudanças associadas à exposição à Eletrobras.

- Público responsável: equipes de pesquisa, órgãos reguladores e instituições de planejamento energético.

- Indicador de acompanhamento: número de variáveis de controle incorporadas, qualidade da amostra, desempenho dos testes de robustez e estabilidade dos coeficientes.

Recomendação 3 – Padronizar a divulgação e a comparabilidade dos indicadores de continuidade

- Problema identificado: a série DEC/FEC de 2017–2019 tem metodologia diferente da série ponderada de 2020–2025.

- Evidências utilizadas: documentação das 36 observações históricas não ponderadas e das 72 observações mensais do painel ponderado de 2020–2025 por indicador.

- Ação recomendada: manter notas metodológicas junto às séries, disponibilizar pesos e universos de conjuntos, e publicar séries retrocalculadas ou paralelas quando a metodologia mudar.

- Resultado esperado: evitar comparações temporais indevidas e facilitar a interpretação pública da qualidade da continuidade.

- Público responsável: ANEEL e distribuidoras de energia elétrica.

- Indicador de acompanhamento: proporção de séries com metadados completos, cobertura por conjunto e disponibilidade de metodologias comparáveis.


### 6.3 Priorização das recomendações

Quadro 6 – Priorização das recomendações

| Recomendação | Impacto esperado | Viabilidade | Prioridade |
| --- | --- | --- | --- |
| Médias tarifárias ponderadas e simples | Alto | Média | Alta |
| Aprofundamento de avaliação institucional com controles | Alto | Média/Baixa | Alta |
| Padronização e documentação de DEC/FEC | Alto | Média | Alta |

> Fonte: avaliação qualitativa da equipe, considerando relevância para a interpretação e disponibilidade potencial de dados.


### 6.4 Benefícios esperados

As recomendações podem reduzir ambiguidades na divulgação das médias tarifárias, ampliar a comparabilidade temporal e tornar as análises mais úteis para consumidores, pesquisadores e órgãos públicos. Indicadores de cobertura e qualidade reforçam a rastreabilidade do ETL e apoiam atualizações periódicas do dashboard.


## 7. DASHBOARD INTERATIVO


### 7.1 Apresentação

O produto técnico desenvolvido é um dashboard web estático publicado pelo GitHub Pages e alimentado por um arquivo JSON exportado do Google Colab. A interface permite carregar automaticamente os dados publicados ou selecionar um JSON local. O desenvolvimento foi realizado em HTML, CSS e JavaScript, sem dependência de um serviço de banco de dados em tempo de execução.

O painel contém visão geral, filtros por intervalo de anos e indicador, séries temporais, tarifas, preços e IPCA, consumo EPE, DEC/FEC, cobertura e método, mapas de calor de correlações, boxplots e comparações estatísticas por fase.


### 7.2 Principais insights

- Os filtros de ano permitem observar a evolução de 2017 a 2025 ou restringir a janela temporal selecionada.

- Os mapas de calor exibem Pearson e Spearman para níveis, primeiras diferenças e variações interanuais (YoY).

- Os boxplots comparam as distribuições mensais entre 2017–2021, 2022 e 2023–2025, com mediana, quartis, bigodes e observações atípicas; a interface informa unidade, fonte e significado do indicador.

- A comparação estatística exibe médias e medianas por fase, regressões HAC, comparação entre a média geral e o painel tarifário fixo e sensibilidade das defasagens.

- A seção de cobertura e método apresenta as ausências por variável e as ressalvas sobre EPE e DEC/FEC.


### 7.3 Links de acesso

Dashboard público: [Acessar o dashboard](https://kupp89.github.io/dashboard-eletrobras/?versao=36)

Repositório: [Abrir o GitHub](https://github.com/kupp89/dashboard-eletrobras)

Notebook Google Colab: [Abrir o notebook](https://colab.research.google.com/drive/1PS2czuC2KntPG3-Ho_kUDOcRgNG2ZWCY)

Ferramentas utilizadas: Google Colab, Google Drive, Python e bibliotecas de análise de dados, HTML, CSS, JavaScript e GitHub Pages.


## 8. STORYTELLING – VÍDEO DE APRESENTAÇÃO

Vídeo de apresentação no YouTube: [Assistir ao vídeo](https://www.youtube.com/watch?v=lOy0CJxhVow)

Duração: confirmar no YouTube (o enunciado do projeto estabelece o limite máximo de 7 minutos).

Breve descrição da narrativa: apresentar inicialmente a pergunta sobre os possíveis reflexos da privatização da Eletrobras para o consumidor; explicar por que 2022 foi tratado como ano de transição; mostrar a construção da base com dados de tarifas, IPCA, consumo e continuidade; destacar a diferença entre variação nominal e real das tarifas, o aumento do consumo residencial Cativo e a evolução dos indicadores DEC/FEC; concluir com as limitações causais e recomendações de transparência e aprofundamento.


## 9. CONCLUSÕES


### 9.1 Síntese dos resultados

O projeto integrou bases públicas do setor elétrico brasileiro e construiu uma série mensal nacional de 108 meses, de janeiro de 2017 a dezembro de 2025. O conjunto de dados permitiu examinar tarifas, inflação, consumo residencial e continuidade do fornecimento, além de gerar estatísticas descritivas, correlações, regressões segmentadas e um dashboard interativo.

A tarifa total nominal média mensal entre distribuidoras foi 32,92% maior em 2023–2025 do que em 2017–2021. Entretanto, a tarifa real média mensal na base de 2020 variou apenas +0,47%, indicando estabilidade aproximada em termos reais na comparação entre essas fases. Na série anual, a tarifa nominal aumentou 59,84% entre 2017 e 2025, enquanto a tarifa real na base 2017 aumentou aproximadamente 6,15%.

O consumo residencial Cativo da EPE também aumentou entre as fases, mas a análise não isolou a causa. DEC e FEC diminuíram na série anual ponderada de 2020–2025, o que descreve evolução favorável da continuidade informada pela ANEEL, sem permitir atribuição à privatização da Eletrobras. Correlações e regressões acrescentaram evidência sobre associações e mudanças de tendência, mas as conclusões permanecem no campo descritivo e associativo.


### 9.2 Objetivos alcançados

Foram atendidos os objetivos de aquisição e integração de dados, padronização e validação das bases, construção de séries mensais e anuais, documentação de cobertura, aplicação de estatística descritiva, correlações de Pearson e Spearman, regressões segmentadas com erros HAC, análise de sensibilidade e desenvolvimento do dashboard. A etapa preditiva não foi realizada, conforme o caráter opcional previsto no template. A identificação causal não foi alcançada, pois exigiria dados e desenho metodológico adicionais.


### 9.3 Contribuições do projeto

A principal contribuição técnica é uma base integrada rastreável, acompanhada de tabelas auxiliares, auditorias e metadados que explicitam cobertura e limitações. O dashboard facilita a exploração das séries e a comunicação de resultados por meio de filtros, gráficos temporais, mapas de calor, boxplots e comparações estatísticas. O trabalho também demonstra a importância de distinguir indicadores setoriais de medidas diretas da conta final do consumidor.

A estrutura e a apresentação deste relatório foram organizadas com referência às normas ABNT NBR 14724:2024, NBR 10520:2023 e NBR 6023:2025 [8–10].


### 9.4 Limitações

- A análise é observacional e não possui grupo de controle equivalente; choques simultâneos, como pandemia, crise hídrica, mudanças regulatórias, tributos, encargos e custos de geração e transmissão, podem influenciar os resultados.

- TUSD + TE não incorpora necessariamente todos os tributos, bandeiras, encargos, subsídios, consumo individual e condições de faturamento; portanto, não equivale à conta final.

- As médias tarifárias não são ponderadas pelo número de unidades consumidoras em todas as análises, e a cobertura/composição de distribuidoras varia ao longo do tempo.

- A série EPE integrada representa consumo residencial Cativo e não inclui automaticamente o mercado Livre.

- Dois registros negativos da EPE foram preservados e documentados, somando −1.060,271 MWh; a causa não foi corrigida sem documentação da fonte.

- DEC/FEC 2017–2019 usa média histórica simples não ponderada, enquanto 2020–2025 utiliza ponderação por NumCon; não se deve concatenar os segmentos como se fossem homogêneos.

- DEC/FEC são indicadores de distribuição e não medem diretamente a qualidade dos ativos de geração e transmissão da Eletrobras.

- Correlação e regressão podem refletir tendências comuns e variáveis derivadas; erros HAC não eliminam viés por variáveis omitidas.

- O painel tarifário fixo contempla seis distribuidoras e funciona como análise de sensibilidade, não como representação automática de todo o mercado.


### 9.5 Trabalhos futuros

Trabalhos futuros podem ampliar a representatividade das médias tarifárias por meio de ponderação pelo número de unidades consumidoras e de painéis fixos com maior cobertura; incorporar tributos, encargos, bandeiras tarifárias, custos de compra de energia, hidrologia, PLD e câmbio; ampliar a análise de consumo para outros ambientes de contratação, mantendo universos separados; e buscar séries DEC/FEC retrocalculadas com metodologia homogênea. Também se recomenda avaliar desenhos comparativos com grupo de controle e testes de tendências paralelas, caso existam dados adequados. Essas extensões são propostas para pesquisas posteriores e não constituem resultados deste estudo.


## REFERÊNCIAS

[1] TRIBUNAL DE CONTAS DA UNIÃO (TCU). Pesquisa integrada: processo de capitalização e desestatização da Eletrobras. Disponível em: https://pesquisa.apps.tcu.gov.br/redireciona/acordao-completo/ACORDAO-COMPLETO-2565559. Acesso em: 2 dez. 2026.

[2] BRASIL. Lei nº 14.182, de 12 de julho de 2021. Dispõe sobre a desestatização da empresa Centrais Elétricas Brasileiras S.A. (Eletrobras). Disponível em: https://www.planalto.gov.br/ccivil_03/_ato2019-2022/2021/lei/l14182.htm. Acesso em: 2 dez. 2026.

[3] AGÊNCIA NACIONAL DE ENERGIA ELÉTRICA (ANEEL). Tarifas de aplicação das distribuidoras de energia elétrica. Portal de Dados Abertos. Disponível em: https://dadosabertos.aneel.gov.br/dataset/tarifas-distribuidoras-energia-eletrica. Acesso em: 2 dez. 2026.

[4] AGÊNCIA NACIONAL DE ENERGIA ELÉTRICA (ANEEL). Indicadores coletivos de continuidade (DEC e FEC). Portal de Dados Abertos. Disponível em: https://dadosabertos.aneel.gov.br/dataset/indicadores-coletivos-de-continuidade-dec-e-fec. Acesso em: 2 dez. 2026.

[5] EMPRESA DE PESQUISA ENERGÉTICA (EPE). Dados do consumo mensal de energia elétrica. Disponível em: https://www.epe.gov.br/pt/publicacoes-dados-abertos/dados-abertos/dados-do-consumo-mensal-de-energia-eletrica. Acesso em: 2 dez. 2026.

[6] EMPRESA DE PESQUISA ENERGÉTICA (EPE). Consumo mensal de energia elétrica: dicionário de dados. Disponível em: https://www.epe.gov.br/sites-pt/publicacoes-dados-abertos/dados-abertos/Documents/Consumo-Mensal-Dicionario-de-Dados.pdf. Acesso em: 2 dez. 2026.

[7] INSTITUTO BRASILEIRO DE GEOGRAFIA E ESTATÍSTICA (IBGE). Índice Nacional de Preços ao Consumidor Amplo (IPCA): informações técnicas e metodologia. Disponível em: https://www.ibge.gov.br/estatisticas/economicas/precos-e-custos/9256-indice-nacional-de-precos-ao-consumidor-amplo.html. Acesso em: 2 dez. 2026.

[8] ASSOCIAÇÃO BRASILEIRA DE NORMAS TÉCNICAS. ABNT NBR 14724: informação e documentação: trabalhos acadêmicos: apresentação. Rio de Janeiro: ABNT, 2024.

[9] ASSOCIAÇÃO BRASILEIRA DE NORMAS TÉCNICAS. ABNT NBR 10520: informação e documentação: citações em documentos: apresentação. Rio de Janeiro: ABNT, 2023.

[10] ASSOCIAÇÃO BRASILEIRA DE NORMAS TÉCNICAS. ABNT NBR 6023: informação e documentação: referências: elaboração. 3. ed. Rio de Janeiro: ABNT, 2025.


## APÊNDICE A – DEFINIÇÕES DOS PRINCIPAIS INDICADORES

| Indicador | Definição operacional no projeto | Cuidados de interpretação |
| --- | --- | --- |
| TUSD | Tarifa de Uso do Sistema de Distribuição, em R$/MWh. | Componente de uso da rede; não é a conta final. |
| TE | Tarifa de Energia, em R$/MWh. | Componente de energia homologada. |
| Tarifa total | Soma de TUSD + TE em registros e agregações comparáveis. | Não inclui necessariamente todos os componentes da fatura. |
| Tarifa real | Tarifa nominal corrigida pelo IPCA para uma base de preços definida. | Não comparar valores de bases diferentes sem conversão. |
| IPCA geral | Variação percentual mensal do índice geral de preços. | Taxa mensal; não é o nível acumulado dos preços. |
| Energia elétrica residencial | Variação mensal do subitem de energia elétrica residencial no IPCA. | Taxa de variação; não é o nível do preço. |
| Consumo EPE Cativo | Consumo residencial do ambiente Cativo na série SAM integrada. | Não inclui automaticamente o mercado Livre. |
| MWh por UC | Consumo agregado dividido pelo número agregado de unidades consumidoras. | Razão agregada; não representa residência individual. |
| DEC | Duração Equivalente de Interrupção por Unidade Consumidora. | Expresso em horas; comparar metodologias com ressalvas. |
| FEC | Frequência Equivalente de Interrupção por Unidade Consumidora. | Expresso em interrupções; comparar metodologias com ressalvas. |
| HAC / Newey–West | Correção robusta de erros-padrão para heterocedasticidade e autocorrelação. | Não resolve viés de variável omitida nem identifica causalidade. |

> Fonte: elaboração própria a partir das definições operacionais e das fontes oficiais [3–7].


## APÊNDICE B – ARTEFATOS TÉCNICOS DO PROJETO

- Notebook Google Colab: Abrir o notebook

- Vídeo de storytelling: Assistir no YouTube

- Base integrada exportada: dashboard_eletrobras_dados_2017_2025.json, com 108 meses e 19 tabelas analíticas.

- Dashboard web: interface HTML publicada via GitHub Pages, com filtros interativos, gráficos de séries, mapas de calor, boxplots e tabelas estatísticas.

- Repositório: kupp89/dashboard-eletrobras. A página pública utiliza o JSON exportado pelo notebook; para reprodução integral, conservar também as bases tratadas e o script de exportação.

> Nota de atualização: este relatório consolida a versão de dados exportada em 28/11/2026 e a versão v36 do dashboard, cuja implantação foi verificada como concluída em 29/11/2026. Alterações posteriores nas fontes oficiais ou no notebook poderão modificar os resultados.