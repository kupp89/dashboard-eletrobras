# Relatório ETL — Extração, transformação e carga

## 1. Objetivo e ambiente

O processo ETL foi desenvolvido no Google Colab, com armazenamento de arquivos brutos e tratados no Google Drive. O fluxo incluiu aquisição das bases, inspeção das estruturas, padronização de tipos e categorias, validação temporal e geográfica, criação de variáveis derivadas, consolidação e exportação para uso analítico e alimentação do dashboard.

O calendário integrado cobre janeiro de 2017 a dezembro de 2025, totalizando 108 meses. As ausências de cobertura foram mantidas como valores nulos, em vez de serem preenchidas artificialmente com zero.

## 2. Fontes de dados

| Fonte | Dados obtidos | Recorte e utilização |
|---|---|---|
| ANEEL — tarifas de aplicação | TE e TUSD homologadas, datas de vigência, distribuidora, CNPJ, classe, subgrupo, modalidade e unidade | 2017–2025; seleção residencial principal e agregações por distribuidora, mês e ano |
| ANEEL — continuidade | Indicadores coletivos DEC e FEC e informações associadas à apuração | 2017–2019: série histórica simples; 2020–2025: painel ponderado por NumCon |
| EPE — consumo mensal | Consumo e número de consumidores por classe, UF, região, sistema e ambiente de contratação | 2017–2025; série nacional residencial do ambiente Cativo |
| IBGE — IPCA | Variação mensal do IPCA geral e do subitem energia elétrica residencial | 2017–2025; análise da inflação e deflação das tarifas |

Fontes institucionais: [ANEEL — tarifas](https://dadosabertos.aneel.gov.br/dataset/tarifas-distribuidoras-energia-eletrica), [ANEEL — DEC/FEC](https://dadosabertos.aneel.gov.br/dataset/indicadores-coletivos-de-continuidade-dec-e-fec), [EPE — consumo mensal](https://www.epe.gov.br/pt/publicacoes-dados-abertos/dados-abertos/dados-do-consumo-mensal-de-energia-eletrica) e [IBGE — IPCA](https://www.ibge.gov.br/estatisticas/economicas/precos-e-custos/9256-indice-nacional-de-precos-ao-consumidor-amplo).

## 3. Extração

| Fonte | Método de extração | Ferramenta / formato original |
|---|---|---|
| ANEEL — tarifas | Download do conjunto de dados públicos e leitura local | Google Colab / CSV |
| ANEEL — DEC/FEC | Download dos arquivos históricos e dos conjuntos do período recente | Google Colab / Parquet e tabelas estruturadas |
| EPE | Download e leitura da planilha de consumo mensal | Google Colab / Excel (XLSX) |
| IBGE — IPCA | Obtenção da série mensal pública e leitura dos valores por mês de referência | Google Colab / tabela estruturada |

A base bruta de tarifas da ANEEL inspecionada no fluxo possuía 303.922 registros e 17 colunas. Durante a coleta, ocorreram falhas de conexão e tempos excedidos no acesso automatizado ao portal da ANEEL. Para a série histórica de continuidade, foi necessário realizar download manual do arquivo oficial e retomar a validação a partir do arquivo local.

## 4. Transformação e limpeza

| Operação | Descrição realizada | Justificativa |
|---|---|---|
| Padronização temporal | Conversão dos campos de vigência e dos meses de referência para tipos temporais; formação do calendário de 108 meses | Permitir agregação e integração por mês |
| Conversão numérica | Tratamento de valores tarifários com vírgula decimal antes da conversão numérica | Evitar que valores válidos fossem convertidos em NaN |
| Seleção tarifária | Seleção da categoria residencial principal e separação de registros SCEE em tabela própria | Evitar mistura de modalidades e grupos não comparáveis |
| Unidades e categorias | Inspeção de classe, subgrupo, modalidade, posto tarifário e unidade; registros de demanda não foram tratados como tarifa de energia em R$/MWh | Manter consistência de conceito e unidade |
| Chaves de integração | Uso de CNPJ/identificador de agente, mês e ano na consolidação por distribuidora | Rastrear registros e evitar agregações incompatíveis |
| Valores ausentes e negativos | Ausências de cobertura preservadas como nulos. Dois registros negativos da EPE foram mantidos e documentados | Evitar preenchimento arbitrário e preservar rastreabilidade |
| Exportação | Padronização do tipo da coluna Valor no diagnóstico geográfico EPE e separação das rotinas CSV e Parquet | Evitar que uma falha de tipo interrompesse toda a exportação |

Na EPE, dois registros de consumo negativo foram identificados, somando −1.060,271 MWh. Os valores originais foram preservados e documentados, sem correção arbitrária ou exclusão sem justificativa da fonte. A validação geográfica nacional utilizou a soma das 27 UFs, evitando dupla contagem de agregações regionais.

## 5. Enriquecimento dos dados

| Variável derivada | Método de criação | Finalidade |
|---|---|---|
| Tarifa total nominal | Soma de TUSD + TE em registros e agregações comparáveis | Representar as duas componentes de aplicação |
| Tarifa total real | Deflação da tarifa nominal por índice IPCA, com base de preços definida | Separar variação nominal de variação real |
| Índices de preços | Encadeamento da variação mensal em índice com base dezembro/2019 = 100 | Facilitar comparação da evolução dos preços |
| Consumo por unidade consumidora | Consumo mensal residencial dividido pelo número agregado de unidades consumidoras | Obter razão agregada mensal |
| Período analítico | Classificação em pré-marco, transição e pós-marco | Comparar 2017–2021, 2022 e 2023–2025 |
| Variações temporais | Primeiras diferenças mensais e variações interanuais (YoY) | Analisar mudanças, crescimento e correlações em transformações |

A tarifa real mensal utiliza base média de 2020; a série anual indicada no relatório utiliza base 2017.

## 6. Carga e consolidação

As bases transformadas foram armazenadas em tabelas CSV e Parquet no Google Drive. A série integrada mensal foi consolidada em um calendário de 108 meses e acompanhada por tabelas auxiliares de estatística descritiva, cobertura, comparações por fase, correlações, regressões e auditorias. O JSON final foi gerado pelo exportador do Colab para alimentar o dashboard.

## 7. Caracterização da base final

| Característica | Resultado | Observação |
|---|---|---|
| Fontes institucionais | 3 instituições principais; 4 famílias de dados | ANEEL, EPE e IBGE |
| Calendário integrado | 108 registros mensais | Janeiro/2017 a dezembro/2025 |
| Tabela mensal | 108 linhas e 54 variáveis | Série integrada, indicadores originais e derivados |
| Tabelas analíticas no JSON | 19 tabelas | Séries mensais, resumos, cobertura, correlações e regressões |
| Período abrangido | 2017–2025 | A cobertura efetiva varia por fonte |
| Formatos de armazenamento | CSV, Parquet e JSON | JSON utilizado pelo dashboard web |

## 8. Dicionário resumido

| Variável | Tipo / unidade | Descrição |
|---|---|---|
| Data_ref / Ano / Mes | Data e inteiros | Referência temporal mensal e componentes |
| TUSD_media_distribuidoras | Numérico; R$/MWh | Média mensal da TUSD |
| TE_media_distribuidoras | Numérico; R$/MWh | Média mensal da TE |
| Tarifa_total_media_distribuidoras | Numérico; R$/MWh | Soma de TUSD e TE em agregações comparáveis |
| Tarifa_total_real_base2020 | Numérico; R$/MWh a preços de 2020 | Tarifa total corrigida pelo IPCA |
| IPCA_geral | Numérico; % ao mês | Variação percentual mensal do índice geral |
| Energia_eletrica_residencial | Numérico; % ao mês | Variação mensal do subitem de energia elétrica residencial |
| EPE_Consumo_residencial_MWh | Numérico; MWh/mês | Consumo residencial nacional do ambiente Cativo |
| EPE_MWh_por_unidade_consumidora | Numérico; MWh/UC/mês | Razão entre consumo Cativo agregado e unidades consumidoras |
| DEC / FEC | Numérico; horas/UC e interrupções/UC | Indicadores de continuidade |

## 9. Cuidados de interpretação

- TUSD + TE não inclui necessariamente todos os tributos, encargos, bandeiras, subsídios e condições individuais da fatura.
- As médias tarifárias do estudo não são necessariamente ponderadas pelo número de unidades consumidoras.
- A série residencial EPE utilizada corresponde ao ambiente Cativo e não inclui automaticamente o mercado Livre.
- DEC/FEC de 2017–2019 e 2020–2025 possuem metodologias de agregação diferentes; não devem ser concatenados como uma série homogênea.
- DEC/FEC são indicadores de distribuição e não medem diretamente a qualidade dos ativos de geração e transmissão da Eletrobras.
