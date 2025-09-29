
# =======================================
# Análise Exploratória de Preços de Combustíveis
# =======================================

import pandas as pd
import matplotlib.pyplot as plt

# Configuração de estilo dos gráficos
plt.style.use("seaborn-v0_8")

# =======================================
# 1. Carregando e preparando os dados
# =======================================
df = pd.read_csv("gasolina_2010+.csv", low_memory=False)

df['DATA INICIAL'] = pd.to_datetime(df['DATA INICIAL'])
df['DATA FINAL'] = pd.to_datetime(df['DATA FINAL'])

cols_to_numeric = [
    "MARGEM MÉDIA REVENDA",
    "PREÇO MÉDIO DISTRIBUIÇÃO",
    "DESVIO PADRÃO DISTRIBUIÇÃO",
    "PREÇO MÍNIMO DISTRIBUIÇÃO",
    "PREÇO MÁXIMO DISTRIBUIÇÃO",
    "COEF DE VARIAÇÃO DISTRIBUIÇÃO"
]
for col in cols_to_numeric:
    df[col] = pd.to_numeric(df[col], errors="coerce")

print("Dados carregados com sucesso!")
print("Dimensões:", df.shape)
print(df.head())

# =======================================
# 2. Informações gerais do dataset
# =======================================
print("\nTipos de dados:\n", df.dtypes)
print("\nValores faltantes:\n", df.isna().sum())
print("\nResumo estatístico:\n", df.describe(include="all"))

# =======================================
# 3. Evolução temporal dos preços - Gasolina
# =======================================
df_gas = df[df['PRODUTO'].str.contains("GASOLINA", case=False)]
gas_monthly = df_gas.groupby(df_gas['DATA INICIAL'].dt.to_period("M"))['PREÇO MÉDIO REVENDA'].mean()

gas_monthly.plot(figsize=(12,5), title="Evolução mensal do preço médio da Gasolina")
plt.ylabel("Preço Médio (R$/L)")
plt.xlabel("Ano-Mês")
plt.show()

# =======================================
# 4. Comparação entre regiões
# =======================================
region_prices = df.groupby(['REGIÃO','PRODUTO'])['PREÇO MÉDIO REVENDA'].mean().unstack()

region_prices.plot(kind="bar", figsize=(12,6), title="Preço médio por região e produto")
plt.ylabel("Preço Médio (R$/L)")
plt.show()

print("\nPreço médio por região e produto:\n", region_prices)

# =======================================
# 5. Estados com maior variação
# =======================================
state_variation = df.groupby("ESTADO")['COEF DE VARIAÇÃO REVENDA'].mean().sort_values(ascending=False).head(10)

state_variation.plot(kind="bar", figsize=(10,5), title="Top 10 estados com maior variação de preços")
plt.ylabel("Coef. Variação (Revenda)")
plt.show()

print("\nTop 10 estados com maior variação nos preços:\n", state_variation)

# =======================================
# 6. Margem média de revenda por produto
# =======================================
margin_by_product = df.groupby("PRODUTO")["MARGEM MÉDIA REVENDA"].mean()

margin_by_product.plot(kind="bar", figsize=(10,5), title="Margem média de revenda por produto")
plt.ylabel("Margem Média (R$/L)")
plt.show()

print("\nMargem média de revenda por produto:\n", margin_by_product)

# =======================================
# 7. Correlação entre preço de revenda e distribuição
# =======================================
corr = df[['PREÇO MÉDIO REVENDA','PREÇO MÉDIO DISTRIBUIÇÃO']].corr()
print("\nCorrelação entre preço de revenda e distribuição:\n", corr)
