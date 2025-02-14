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


dados[' NUM_PERIODO_ALUNO'] = pd.to_numeric(dados[' NUM_PERIODO_ALUNO'], errors='coerce')
dados.loc[dados[' NUM_PERIODO_ALUNO'].isna()]
dados[' NUM_PERIODO_ALUNO'] =  pd.to_numeric(dados[' NUM_PERIODO_ALUNO'] )
df=dados

# Remover espaços e garantir que a coluna esteja correta
df.columns = df.columns.str.strip()

# Criar histograma
plt.figure(figsize=(8,6))
n, bins, patches = plt.hist(df["NUM_PERIODO_ALUNO"], bins=np.arange(-1, 22, 1), color='gray', edgecolor='black', alpha=0.7)

# Identificar os principais picos (modas)
picos = np.argsort(n)[-3:]  # Pegamos os 3 maiores valores
for pico in picos:
    plt.text(bins[pico], n[pico] + 2, str(int(n[pico])), ha='center', fontsize=12, color='black', fontweight='bold')

# Configurações do gráfico
plt.xlabel("Semestres")
plt.ylabel("Qty")
plt.xticks(np.arange(0, 22, 2))
plt.title("Distribuição do Tempo de Permanência dos Alunos")
plt.show()
