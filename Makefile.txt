# Nome do interpretador Python
PYTHON=python3
VENV_DIR=venv
ACTIVATE=$(VENV_DIR)/bin/activate

# Nome do script principal
SCRIPT=atv8.py

# Caminho do dataset dentro da pasta dataset/
DATASET_DIR=dataset
DATASET_FILE=$(DATASET_DIR)/curso-55N-2024.csv

# Regra principal: executa o código
all: $(VENV_DIR) $(DATASET_FILE)
	@echo "Executando o script $(SCRIPT)..."
	@source $(ACTIVATE) && $(PYTHON) $(SCRIPT)

# Cria o ambiente virtual se não existir
$(VENV_DIR):
	@echo "Instalando dependências..."
	@./install_dependencies.sh

# Garante que a pasta dataset exista
$(DATASET_DIR):
	@echo "Criando pasta $(DATASET_DIR)..."
	@mkdir -p $(DATASET_DIR)

# Verifica se o dataset existe (pode ser extraído manualmente do ZIP)
$(DATASET_FILE): | $(DATASET_DIR)
	@if [ ! -f $(DATASET_FILE) ]; then echo "ATENÇÃO: O arquivo de dados não foi encontrado dentro da pasta 'dataset'. Extraia o ZIP corretamente."; fi

# Remove o ambiente virtual
clean:
	@echo "Removendo o ambiente virtual $(VENV_DIR)..."
	@rm -rf $(VENV_DIR)

# Ajuda
help:
	@echo "Comandos disponíveis:"
	@echo "  make all    - Roda o programa Python"
	@echo "  make clean  - Remove o ambiente virtual"
	@echo "  make help   - Exibe esta ajuda"
