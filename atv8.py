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
# Garantir que a coluna seja numérica
df["NUM_PERIODO_ALUNO"] = pd.to_numeric(df["NUM_PERIODO_ALUNO"], errors="coerce")

# Remover espaços em branco e padronizar os valores da coluna SEXO
df["SEXO"] = df["SEXO"].astype(str).str.strip().str.upper()

# Filtrar apenas valores "M" e "F"
df = df[df["SEXO"].isin(["M", "F"])]

# Analisar impacto da forma de entrada
df_entrada = df.groupby(["TIPO_COTA", "SEXO"])["NUM_PERIODO_ALUNO"].mean().unstack()

# Plot do gráfico de barras
df_entrada.plot(kind='bar', figsize=(10, 6), colormap='viridis', edgecolor='black')
plt.xlabel("Forma de Entrada")
plt.ylabel("Tempo Médio de Permanência")
plt.title("Tempo Médio de Permanência por Tipo de Cota e Sexo")
plt.xticks(rotation=45)
plt.legend(title="Sexo")
plt.grid(axis="y", linestyle="--", alpha=0.7)

plt.show()
