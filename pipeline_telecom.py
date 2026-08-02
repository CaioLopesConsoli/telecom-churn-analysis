import pandas as pd

# =============================================
# PIPELINE DE ANÁLISE DE CHURN - TELECOMUNICAÇÕES
# =============================================

clientes = pd.DataFrame({
    "id_cliente": range(1, 51),
    "nome": [f"Cliente_{i}" for i in range(1, 51)],
    "plano": ["Basic", "Premium", "Basic", "Premium", "Basic"] * 10,
    "tempo_contrato_meses": [3, 24, 6, 36, 2, 18, 8, 30, 4, 42,
                              5, 12, 7, 48, 1, 24, 9, 36, 10, 18,
                              15, 6, 22, 40, 3, 28, 11, 32, 8, 20,
                              25, 14, 18, 45, 6, 33, 16, 27, 9, 38,
                              4, 21, 13, 44, 7, 29, 12, 35, 5, 41],
    "consumo_gb": [5.0, 45.0, 8.0, 120.0, 3.0, 90.0, 12.0, 75.0, 6.0, 110.0,
                   4.0, 95.0, 7.0, 130.0, 2.0, 85.0, 9.0, 100.0, 11.0, 115.0,
                   6.5, 88.0, 8.5, 125.0, 3.5, 92.0, 10.0, 78.0, 5.5, 108.0,
                   4.5, 98.0, 7.5, 135.0, 2.5, 82.0, 9.5, 105.0, 11.5, 118.0,
                   5.0, 91.0, 8.0, 128.0, 3.0, 95.0, 10.5, 80.0, 6.0, 112.0],
    "valor_mensal": [49.9, 199.9, 49.9, 199.9, 49.9, 199.9, 49.9, 199.9, 49.9, 199.9] * 5,
    "reclamacoes": [0, 1, 2, 0, 3, 0, 1, 0, 2, 0,
                    4, 0, 1, 0, 5, 1, 0, 0, 2, 0,
                    1, 0, 3, 0, 2, 1, 0, 0, 1, 0,
                    3, 0, 2, 0, 4, 0, 1, 0, 2, 0,
                    0, 1, 2, 0, 3, 0, 1, 0, 0, 1],
    "suporte_acionado": [True, False, True, False, True, False, False, False, True, False,
                         True, False, False, False, True, True, False, False, True, False,
                         False, False, True, False, True, False, False, False, True, False,
                         True, False, True, False, True, False, False, False, True, False,
                         False, False, True, False, True, False, True, False, False, False],
    "churn": [True, False, True, False, True, False, False, False, True, False,
              True, False, False, False, True, False, False, False, True, False,
              False, False, True, False, True, False, False, False, True, False,
              True, False, True, False, True, False, False, False, True, False,
              False, False, True, False, True, False, False, False, False, False]
})

# =============================================
# 1. VISÃO GERAL DO DATASET
# =============================================

print("=" * 55)
print("PIPELINE DE ANÁLISE DE CHURN - TELECOMUNICAÇÕES")
print("=" * 55)
print(f"\nTotal de clientes: {len(clientes)}")
print(f"Taxa geral de churn: {clientes['churn'].mean() * 100:.1f}%")
print(f"Receita mensal total: R$ {clientes['valor_mensal'].sum():,.2f}")
print(f"Período médio de contrato: {clientes['tempo_contrato_meses'].mean():.1f} meses")

# =============================================
# 2. CHURN POR PLANO
# =============================================

print("\n--- Churn por Plano ---")
churn_plano = clientes.groupby("plano").agg(
    total_clientes=("id_cliente", "count"),
    taxa_churn=("churn", "mean"),
    receita_total=("valor_mensal", "sum"),
    reclamacoes_media=("reclamacoes", "mean")
).round(2)
churn_plano["taxa_churn"] = (churn_plano["taxa_churn"] * 100).round(1)
print(churn_plano)

# =============================================
# 3. CLIENTES EM RISCO
# =============================================

print("\n--- Clientes em Risco de Churn ---")
em_risco = clientes[
    (clientes["churn"] == False) &
    (clientes["reclamacoes"] >= 1) &
    (clientes["tempo_contrato_meses"] <= 18)
].sort_values("reclamacoes", ascending=False)

# =============================================
# 4. ANÁLISE DE CONSUMO
# =============================================

print("\n--- Consumo Médio por Plano ---")
consumo = clientes.groupby("plano")["consumo_gb"].agg(["mean", "min", "max"]).round(2)
print(consumo)

# =============================================
# 5. IMPACTO FINANCEIRO DO CHURN
# =============================================

print("\n--- Impacto Financeiro do Churn ---")
receita_perdida = clientes[clientes["churn"] == True]["valor_mensal"].sum()
receita_retida = clientes[clientes["churn"] == False]["valor_mensal"].sum()
print(f"Receita perdida com churn: R$ {receita_perdida:,.2f}")
print(f"Receita retida: R$ {receita_retida:,.2f}")
print(f"Percentual de receita perdida: {receita_perdida / clientes['valor_mensal'].sum() * 100:.1f}%")

# =============================================
# 6. RELATÓRIO EXECUTIVO
# =============================================

print("\n" + "=" * 55)
print("RELATÓRIO EXECUTIVO")
print("=" * 55)

plano_maior_churn = clientes.groupby("plano")["churn"].mean().idxmax()
cliente_mais_reclamacoes = clientes.loc[clientes["reclamacoes"].idxmax(), "id_cliente"]
media_contrato_churn = clientes[clientes["churn"] == True]["tempo_contrato_meses"].mean()

print(f"\nPlano com maior taxa de churn: {plano_maior_churn}")
print(f"Cliente com mais reclamações: {cliente_mais_reclamacoes}")
print(f"Tempo médio de contrato antes do churn: {media_contrato_churn:.1f} meses")
print(f"Total de clientes em risco identificados: {len(em_risco)}")
print(f"Receita em risco: R$ {em_risco['valor_mensal'].sum():,.2f}")