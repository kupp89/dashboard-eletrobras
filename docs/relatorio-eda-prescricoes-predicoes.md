# Relatório EDA, análises diagnósticas, predições e prescrições

## 1. Objetivo da EDA

A análise exploratória buscou compreender a evolução temporal e a distribuição das tarifas, da inflação, do consumo residencial e dos indicadores de continuidade. Foram examinadas cobertura, dados ausentes, medidas de tendência central e dispersão, mudanças entre períodos e relações entre séries.

O calendário integrado contém 108 meses, entre janeiro de 2017 e dezembro de 2025. As fases comparadas são 2017–2021 (anterior), 2022 (transição) e 2023–2025 (posterior).

## 2. Estatística descritiva

| Variável | N | Média | Mediana | Mínimo | Máximo | Desvio-padrão |
|---|---:|---:|---:|---:|---:|---:|
| TUSD média (R$/MWh) | 108 | 386,49 | 381,39 | 286,74 | 524,77 | 67,47 |
| TE média (R$/MWh) | 108 | 228,60 | 228,58 | 144,00 | 267,93 | 28,06 |
| Tarifa total nominal (R$/MWh) | 108 | 615,09 | 604,33 | 443,27 | 786,30 | 92,57 |
| Tarifa total real — base 2020 (R$/MWh) | 108 | 555,57 | 561,63 | 494,69 | 583,01 | 19,71 |
| IPCA geral (% ao mês) | 108 | 0,408 | 0,345 | −0,680 | 1,620 | 0,395 |
| Consumo residencial EPE Cativo (MWh/mês) | 108 | 12.840.469 | 12.567.525 | 10.428.345 | 16.496.707 | 1.446.552 |
| Consumo por UC (MWh/UC/mês) | 108 | 0,1680 | 0,1667 | 0,1487 | 0,1990 | 0,0113 |
| DEC ponderado (h/UC/mês) | 72 | 0,861 | 0,840 | 0,632 | 1,179 | 0,140 |
| FEC ponderado (interrupções/UC/mês) | 72 | 0,431 | 0,429 | 0,326 | 0,567 | 0,060 |

DEC e FEC mensais cobrem 2020–2025; as unidades seguem a série mensal integrada. Os indicadores anuais oficiais são apresentados separadamente.

## 3. Padrões e hipóteses exploratórias

O principal padrão tarifário é a diferença entre as trajetórias nominal e real. A tarifa nominal anual cresce de forma contínua entre 2017 e 2025; em termos reais, o aumento é mais moderado e apresenta oscilações. Nas médias mensais por fase, a tarifa real fica próxima entre os períodos anterior e posterior, enquanto a nominal aumenta.

| Indicador | 2017–2021 | 2023–2025 | Diferença |
|---|---:|---:|---:|
| Tarifa total nominal média mensal | R$ 543,97/MWh | R$ 723,03/MWh | +32,92% |
| Tarifa total real média mensal, base 2020 | R$ 555,73/MWh | R$ 558,32/MWh | +0,47% |
| Consumo residencial EPE Cativo médio mensal | 11,88 milhões MWh | 14,48 milhões MWh | +21,89% |
| Consumo por unidade consumidora | 0,1634 MWh/UC | 0,1771 MWh/UC | +8,39% |

As hipóteses exploratórias tiveram os seguintes resultados:

| Hipótese | Evidência | Resultado |
|---|---|---|
| A tarifa nominal média foi maior em 2023–2025 | R$ 543,97/MWh para R$ 723,03/MWh (+32,92%) | Compatível com os dados; não comprova causalidade |
| A tarifa real cresceu em magnitude semelhante à nominal | R$ 555,73/MWh para R$ 558,32/MWh (+0,47%) | Não corroborada na magnitude nominal; estabilidade real aproximada |
| O consumo residencial Cativo aumentou na fase posterior | 11,88 para 14,48 milhões de MWh/mês (+21,89%) | Compatível com a série; causas não isoladas |
| DEC e FEC melhoraram entre 2020 e 2025 | DEC −18,53%; FEC −22,50% | Compatível com a série ponderada; não atribuir à privatização |

## 4. Continuidade do fornecimento

| Ano | Conjuntos | DEC (h/UC) | FEC (interrupções/UC) |
|---|---:|---:|---:|
| 2020 | 3.128 | 11,586 | 6,101 |
| 2021 | 3.115 | 11,838 | 6,038 |
| 2022 | 3.112 | 11,223 | 5,496 |
| 2023 | 3.116 | 10,458 | 5,180 |
| 2024 | 3.132 | 10,282 | 4,915 |
| 2025 | 3.016 | 9,439 | 4,728 |

O DEC anual ponderado diminuiu de 11,586 para 9,439 horas por unidade consumidora entre 2020 e 2025 (−18,53%). O FEC diminuiu de 6,101 para 4,728 interrupções por unidade consumidora (−22,50%). Essa evolução descreve os indicadores reportados pela ANEEL no painel observado, sem demonstrar que a privatização tenha causado a melhoria.

A série histórica de 2017–2019 utiliza média simples sem ponderação por NumCon; por isso, não foi conectada à série ponderada de 2020–2025 como se ambas tivessem metodologia uniforme.

## 5. Correlações

Foram calculadas correlações de Pearson e Spearman em três transformações: níveis, primeiras diferenças mensais e variações interanuais (YoY). Pearson mede associação linear; Spearman avalia associação monotônica com base nos postos.

| Transformação | Par de variáveis | Pearson | Spearman | N pares |
|---|---|---:|---:|---:|
| Níveis | Tarifa nominal × índice IPCA geral | 0,978 | 0,998 | 108 |
| Níveis | DEC × FEC | 0,923 | 0,920 | 72 |
| Níveis | Consumo EPE × MWh/UC | 0,900 | 0,874 | 108 |
| 1ª diferença | Consumo EPE × MWh/UC | 0,997 | 0,996 | 107 |
| 1ª diferença | Tarifa nominal × tarifa real | 0,885 | 0,828 | 107 |
| YoY | Consumo EPE × MWh/UC | 0,989 | 0,985 | 96 |
| YoY | DEC × FEC | 0,691 | 0,659 | 60 |

Associações elevadas em níveis podem refletir tendências temporais comuns. A correlação entre consumo EPE e MWh por unidade consumidora exige cautela porque as variáveis são matematicamente relacionadas. Correlações não demonstram causalidade.

## 6. Análises diagnósticas e regressões segmentadas

O projeto estimou regressões segmentadas com erros HAC/Newey–West para examinar mudanças de nível e inclinação após 2023, mantendo 2022 como período de transição. A especificação principal utilizou 12 defasagens HAC e foi acompanhada por análise de sensibilidade.

| Variável / modelo | N | Mudança de nível pós-2023 | p HAC nível | Mudança de inclinação/mês | p HAC inclinação |
|---|---:|---:|---:|---:|---:|
| Tarifa total nominal — média geral | 108 | +23,604 R$/MWh | 0,00085 | −0,898 R$/MWh | 0,00029 |
| Tarifa total real — média geral | 108 | −26,190 R$/MWh | 0,10525 | −1,515 R$/MWh | 0,00026 |
| Tarifa real — painel fixo | 108 | −35,351 R$/MWh | 0,25216 | −2,666 R$/MWh | 0,00140 |
| Consumo residencial EPE | 108 | +454.678 MWh | 0,11998 | +20.703 MWh/mês | 0,09814 |
| MWh por unidade consumidora | 108 | +0,00118 MWh/UC | 0,75154 | +0,000139 MWh/UC/mês | 0,36794 |
| DEC ponderado | 72 | −0,0763 | 0,07798 | −0,00247/mês | 0,19596 |
| FEC ponderado | 72 | −0,0347 | 0,00568 | −0,000178/mês | 0,73411 |

A tarifa total nominal apresentou mudança de nível positiva e estatisticamente significativa, acompanhada de mudança negativa da inclinação mensal. A leitura conjunta é compatível com patamar nominal superior ao previsto pela tendência anterior e desaceleração posterior do ritmo de crescimento; não indica queda nominal da tarifa.

Para a tarifa real, a mudança de nível não foi significativa a 5% na especificação principal, mas a mudança de inclinação foi negativa e significativa. Na análise de sensibilidade, a mudança de nível da tarifa nominal e a mudança de inclinação nominal permaneceram significativas nas quatro estruturas de defasagem avaliadas. A mudança de nível da tarifa real não foi significativa em todas as especificações. Consumo EPE e DEC não apresentaram efeitos robustos a 5% nas especificações examinadas. O resultado do nível do FEC variou entre p = 0,0147 e p = 0,0604 conforme as defasagens.

**Limite de inferência:** a correção HAC melhora a inferência dos erros-padrão diante de heterocedasticidade e autocorrelação, mas não corrige variáveis omitidas, endogeneidade ou ausência de grupo de controle. O desenho observacional não identifica o efeito causal da privatização.

## 7. Análises preditivas

**Esta etapa não foi desenvolvida no escopo atual do projeto.** Não foram produzidas previsões futuras nem modelos treinados e avaliados com amostras de validação. A análise concentrou-se em estatística descritiva, correlações, comparação por fases e regressões segmentadas para descrever mudanças temporais.

Para incluir modelos preditivos em uma etapa futura, seria necessário definir horizonte de previsão, separar amostras de treinamento e teste e avaliar erros de previsão. Projeções não deveriam ser interpretadas como estimativas do efeito causal da privatização.

## 8. Análises prescritivas e recomendações

As recomendações derivam das limitações identificadas e dos resultados descritivos. O objetivo é melhorar a qualidade da informação disponível ao consumidor, a comparabilidade dos indicadores e a capacidade de futuras avaliações.

### Recomendação 1 — Ampliar a representatividade das médias tarifárias

As médias utilizadas não são ponderadas pelo número de unidades consumidoras e a composição das distribuidoras varia ao longo do tempo. Recomenda-se divulgar e calcular, em paralelo, médias simples e médias ponderadas por unidades consumidoras, com regras de cobertura e composição transparentes.

**Acompanhamento:** cobertura de distribuidoras e unidades consumidoras, diferença entre médias simples e ponderadas e estabilidade do painel.

### Recomendação 2 — Aprofundar a avaliação de mudanças regulatórias e institucionais

Futuras análises devem incorporar variáveis explicativas e controles que ajudem a distinguir tendências gerais do setor de mudanças associadas à exposição à Eletrobras. A avaliação pode ser aprofundada com desenho de painel e grupo de comparação, quando houver dados adequados.

### Recomendação 3 — Padronizar a divulgação e a comparabilidade de DEC/FEC

A série DEC/FEC de 2017–2019 tem metodologia diferente da série ponderada de 2020–2025. Recomenda-se documentar as regras de agregação, disponibilizar metadados e explicitar mudanças metodológicas para evitar comparações temporais inadequadas.

### Priorização

| Recomendação | Impacto esperado | Viabilidade | Prioridade |
|---|---|---|---|
| Médias tarifárias ponderadas e simples | Alto | Média | Alta |
| Aprofundamento da avaliação institucional com controles | Alto | Média/Baixa | Alta |
| Padronização e documentação de DEC/FEC | Alto | Média | Alta |

## 9. Síntese

A análise observou aumento expressivo das tarifas nominais e estabilidade aproximada das médias reais entre as fases anterior e posterior. Também identificou aumento do consumo residencial Cativo e redução dos indicadores DEC/FEC na série ponderada de 2020–2025. As correlações e regressões ajudam a caracterizar associações e mudanças temporais, mas não isolam a privatização de fatores simultâneos, como inflação, encargos, tributos, hidrologia, custos de geração e transmissão, mudanças regulatórias e condições locais de distribuição.

**Dashboard interativo:** https://kupp89.github.io/dashboard-eletrobras/?versao=36
