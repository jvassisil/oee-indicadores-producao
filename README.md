# Sistema de Indicadores de Produtividade Industrial

Programa em Python que calcula OEE (Eficiência Global do Equipamento) a partir de registros de produção, identifica as principais causas de parada com Pareto e gera gráficos e relatório em Excel.

## Problema

Fábricas registram produção e paradas, mas muitas vezes não transformam esses dados em indicadores. Este projeto automatiza o cálculo do OEE e mostra onde estão as maiores perdas.

## Método e equações

- Disponibilidade = (tempo planejado − paradas) / tempo planejado
- Desempenho = (ciclo ideal × produzidas) / tempo operando
- Qualidade = peças boas / produzidas
- OEE = Disponibilidade × Desempenho × Qualidade
- Pareto: % da causa = tempo da causa / tempo total parado; acumulado = soma dos % em ordem decrescente

## Resultados

- OEE médio geral: **73,8%** (meta de classe mundial: 85%)
- Ponto fraco: **desempenho** (cerca de 85%)
- Quebra e Setup respondem por **69,4%** das horas paradas

![Pareto](docs/pareto.png)
![OEE por máquina](docs/oee_por_maquina.png)
![Evolução diária](docs/oee_diario.png)

## Estrutura

```
main.py
data/gerar_dados.py, producao.csv
src/carregar_dados.py, indicadores.py, pareto.py, graficos.py, relatorio.py
tests/test_indicadores.py
docs/ (gráficos e relatório)
```

## Como executar

```
pip install -r requirements.txt
python data/gerar_dados.py
python main.py
python -m pytest
```

## Observação

Os dados são sintéticos (gerados com seed fixa), criados para demonstrar o método empregado.

## Tecnologias

Python, pandas, numpy, matplotlib, openpyxl, pytest