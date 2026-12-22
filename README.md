# Balneabilidade da Costa Baiana

[![Acessar Dashboard](https://img.shields.io/badge/ACESSAR_DASHBOARD_INTERATIVO-00796B?style=for-the-badge&logo=googlechrome&logoColor=white)](https://pedrodiniz474.github.io/balneabilidade-bahia/)

**Pedro Henrique Diniz Matos** · Python, Pandas, Jupyter, Power BI e JavaScript

Onde e quando a água foi considerada imprópria para banho com maior frequência? Analisei **46.844 registros** de 136 pontos em sete regiões, de 8 de janeiro de 2007 a 9 de março de 2020.

[Notebook da análise](notebooks/analise.ipynb) · [Resumo executivo em PowerPoint](relatorios/balneabilidade.pptx) · [Painel HTML para download](docs/index.html)

O dashboard está disponível online, sem necessidade de instalação. Explore os indicadores utilizando os filtros interativos por ano e região da costa. Também é possível baixar a versão HTML para utilização offline.

## Onde priorizar uma nova investigação?

Salvador concentrou **6.281 dos 9.770 registros impróprios** da base (64,29%). Para comparar regiões com diferentes volumes de registros, calculei também a proporção de impróprios dentro de cada região. Em Salvador foram 6.281 de 16.613 classificados (37,81%). Na Costa do Cacau foram 20,23%.

![Proporção de registros impróprios por região no Power BI](relatorios/regioes.png)

Em Boca do Rio (SSA BR 100), 469 de 476 registros classificados indicaram água imprópria (98,53%). O ranking exige pelo menos 30 registros classificados por ponto para reduzir a instabilidade em amostras pequenas. Esse corte exploratório pode excluir locais com poucos registros que também mereçam investigação.

![Ranking histórico de pontos no Power BI](relatorios/pontos.png)

Na comparação mensal agregada, os maiores percentuais ocorreram de maio a julho, com pico em julho (33,73%). O período de 2020 termina em março. Para investigar a relação com chuvas, seria preciso comparar registros de cada local com dados de precipitação em períodos equivalentes.

**Próximo passo** — Atualizar os boletins de Salvador e verificar se o padrão histórico persiste, começando por Boca do Rio. A análise não informa as condições de banho de hoje.

## Tratamento e qualidade dos dados

- Verifiquei valores ausentes e linhas duplicadas exatas. A categoria “Indisponível” aparece em 4.588 registros (9,79%).
- Encontrei 128 divergências entre as colunas regionais. Usei `costa_ponto` pela correspondência com a sigla de `ponto_codigo` e preservei `costa_menu` para auditoria.
- Os indicadores gerais usam todos os registros. Nos gráficos, dividi os impróprios pela soma de próprios e impróprios. Em Salvador, isso explica a diferença entre 31,77% no cartão e 37,81% no gráfico.
- O painel web agrega o CSV por ano, mês, região, ponto e categoria. O filtro de 2020 deixa o ranking vazio porque nenhum ponto alcança o mínimo de 30 registros classificados.

## Como reproduzir

Com Python 3.12, abra o terminal na raiz do projeto. No PowerShell do Windows, execute

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m jupyterlab
```

1. Abra `notebooks/analise.ipynb` e execute as células em ordem, com a pasta `notebooks` como diretório de trabalho.
2. O notebook lê `data/balneabilidade.csv.gz` e gera `data/balneabilidade_tratada.csv` com ano e mês derivados da data de emissão.
3. Em outro terminal na raiz, execute `.\.venv\Scripts\python.exe scripts/atualizar_painel.py` para reconstruir as agregações dentro de `docs/index.html`. O texto do período histórico é fixo e precisa ser revisado se a base mudar.

## Fonte e licença dos dados

Boletins do Instituto do Meio Ambiente e Recursos Hídricos da Bahia (INEMA), organizados por Álvaro Justen e disponibilizados pelo [Brasil.IO](https://brasil.io/dataset/balneabilidade-bahia/balneabilidade/). A base original, a tabela tratada e as agregações derivadas são distribuídas sob [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). As transformações e os critérios analíticos estão documentados no notebook.
