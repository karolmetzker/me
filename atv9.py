import seaborn as sns
import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Definir o caminho do arquivo dentro da pasta 'dataset'
BASE_DIR = os.path.dirname(os.path.abspath(__file__))  # Obtém o diretório do script
DATASET_PATH = os.path.join(BASE_DIR, "dataset", "curso-55N-2024.csv")  # Caminho relativo ao script

# Verifica se o arquivo existe
if not os.path.exists(DATASET_PATH):
    raise FileNotFoundError(f"Arquivo de dados não encontrado: {DATASET_PATH}")

# Carregar os dados
dados = pd.read_csv(DATASET_PATH, sep=';')
df=dados

# Remover espaços extras nos nomes das colunas
df.columns = df.columns.str.strip()
df.drop(columns='NUM_PERIODOS_VERSAO',inplace=True)
# Remover espaços em branco e padronizar os valores da coluna SEXO
df["SEXO"] = df["SEXO"].astype(str).str.strip().str.upper()

# Filtrar apenas valores "M" e "F"
df = df[df["SEXO"].isin(["M", "F"])]
# Converter colunas relevantes para numéricas
df["ANO_EVASAO"] = pd.to_numeric(df["ANO_EVASAO"], errors="coerce")
df["ANO_INGRESSO"] = pd.to_numeric(df["ANO_INGRESSO"], errors="coerce")
df["NUM_PERIODO_ALUNO"] = pd.to_numeric(df["NUM_PERIODO_ALUNO"], errors="coerce")

# Criar a matriz de correlação
correlation_matrix = df.corr(numeric_only=True)

# Visualizar a matriz de correlação com seaborn
plt.figure(figsize=(10, 6))
sns.heatmap(correlation_matrix, annot=True, cmap="coolwarm", fmt=".2f", linewidths=0.5)
plt.title("Matriz de Correlação das Variáveis Numéricas")
plt.show()

# Exibir a matriz de correlação em formato de tabela
print(correlation_matrix)

# Verificar o balanceamento das variáveis categóricas principais
categorical_columns = ["COTISTA", "TIPO_COTA", "SEXO", "ETNIA", "FORMA_EVASAO"]

# Exibir distribuição percentual de cada categoria
for col in categorical_columns:
    print(f"\nDistribuição da variável {col}:")
    print(df[col].value_counts(normalize=True) * 100)
