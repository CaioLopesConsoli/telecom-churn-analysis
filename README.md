# Pipeline de Análise de Churn — Telecomunicações

Pipeline de análise de dados desenvolvido com Python e Pandas para identificar padrões de churn em clientes de uma operadora de telecomunicações.

## Sobre o projeto

Analisa um dataset de 50 clientes identificando fatores de risco de cancelamento, impacto financeiro do churn e clientes que precisam de atenção antes de cancelar.

## Análises realizadas

- Visão geral do dataset com taxa de churn e receita total
- Churn por plano com taxa de cancelamento e média de reclamações
- Identificação de clientes em risco de churn
- Análise de consumo de dados por plano
- Impacto financeiro do churn na receita mensal
- Relatório executivo com principais insights

## Principais insights

- Taxa geral de churn: 32%
- Plano Basic tem o dobro de churn do Premium (40% vs 20%)
- Churn acontece em média aos 8.9 meses de contrato
- 5 clientes em risco identificados com R$ 249,50 de receita em risco

## Tecnologias

- Python 3
- Pandas

## Como rodar

```bash
pip install pandas
python pipeline_telecom.py
```