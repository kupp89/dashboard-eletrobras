# Projeto A3 — Consequências da privatização da Eletrobras para o consumidor

Projeto da Unidade Curricular **Análise de Dados e Big Data**, com local de apresentação em **Salvador – Bahia**, desenvolvido para descrever a evolução de indicadores públicos do setor elétrico brasileiro entre janeiro de 2017 e dezembro de 2025.

O estudo integra dados da ANEEL, EPE e IBGE e examina tarifas de aplicação (TUSD e TE), inflação, consumo residencial Cativo e indicadores de continuidade (DEC e FEC). A análise compara 2017–2021, trata 2022 como período de transição e observa 2023–2025 como fase posterior.

## Acesso rápido

<p align="center">
  <a href="https://kupp89.github.io/dashboard-eletrobras/?versao=36"><strong>ABRIR DASHBOARD INTERATIVO</strong></a>
</p>

**Dashboard publicado:** https://kupp89.github.io/dashboard-eletrobras/?versao=36

- **Notebook Google Colab:** [Abrir notebook](https://colab.research.google.com/drive/1PS2czuC2KntPG3-Ho_kUDOcRgNG2ZWCY)
- **Vídeo de apresentação:** [Assistir no YouTube](https://www.youtube.com/watch?v=lOy0CJxhVow)

## Documentação do projeto

1. **[Apresentação do projeto](docs/apresentacao-do-projeto.md)** — contexto, problema de pesquisa, objetivos, escopo e fontes.
2. **[Relatório ETL](docs/relatorio-etl.md)** — extração, transformação, validação, enriquecimento, consolidação e dicionário de dados.
3. **[Relatório EDA, análises diagnósticas e prescrições](docs/relatorio-eda-prescricoes.md)** — estatística descritiva, padrões, correlações, regressões segmentadas e recomendações.
4. **[Relatório final consolidado](docs/relatorio-final-consolidado.md)** — versão de leitura completa do relatório, com tabelas e apêndices.

## Estrutura técnica

- **index.html:** interface do dashboard publicado no GitHub Pages.
- **exportar_dados_dashboard_eletrobras.py:** script de exportação dos dados tratados para a estrutura consumida pelo painel.
- **data/dashboard_eletrobras_dados_2017_2025.json:** arquivo JSON utilizado pelo dashboard.
- **docs/:** documentação textual do projeto.

O arquivo JSON da pasta data fica acessível publicamente junto com o repositório. Antes de substituí-lo, revise o conteúdo e não publique dados pessoais, credenciais ou arquivos brutos desnecessários.

## Indicadores e metodologia

O calendário integrado possui 108 meses. A base mensal contém 54 variáveis e o JSON do painel reúne 19 tabelas analíticas. Foram realizadas validações de cobertura e consistência, estatística descritiva, correlações de Pearson e Spearman e regressões segmentadas com erros-padrão robustos HAC/Newey–West.

## Cuidados na interpretação dos resultados

- **TUSD + TE não representam a conta final:** podem não incluir todos os tributos, encargos, bandeiras, subsídios e condições individuais de faturamento.
- **As tarifas não são definidas diretamente pela Eletrobras:** os valores analisados são tarifas de aplicação homologadas para distribuidoras pela ANEEL.
- **DEC/FEC medem continuidade na distribuição:** não medem diretamente a qualidade dos ativos de geração e transmissão da Eletrobras.
- **Consumo EPE:** a série utilizada corresponde ao ambiente residencial Cativo e não inclui automaticamente o mercado Livre.
- **Não há identificação causal:** os resultados descrevem associações e mudanças temporais, mas não permitem atribuir causalmente as diferenças observadas à privatização.

## Repositório e dashboard

- Repositório: https://github.com/kupp89/dashboard-eletrobras
- Dashboard: https://kupp89.github.io/dashboard-eletrobras/?versao=36
