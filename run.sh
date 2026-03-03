#!/bin/bash

# Cores para o terminal
GREEN='\033[0;32m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

echo -e "${BLUE}Iniciando o Gerenciador de Estudos Privado - TCU...${NC}"

# Iniciar o backend em segundo plano
echo -e "${GREEN}Iniciando a API (FastAPI)...${NC}"
uv run uvicorn main:app --host 0.0.0.0 --port 8000 --reload &
BACKEND_PID=$!

# Iniciar o frontend em segundo plano usando o dev server do Vite
echo -e "${GREEN}Iniciando a Interface (React)...${NC}"
cd frontend
# Carregar o NVM se existir para garantir a versão do Node
if [ -s "$HOME/.nvm/nvm.sh" ]; then
    source "$HOME/.nvm/nvm.sh"
    nvm use 24 > /dev/null 2>&1
fi
npm run dev -- --host 0.0.0.0 --port 5173 &
FRONTEND_PID=$!

echo -e "${BLUE}====================================================${NC}"
echo -e "${GREEN}Aplicação iniciada com sucesso!${NC}"
echo -e "Acesse a interface no navegador: ${BLUE}http://localhost:5173${NC}"
echo -e "Acesse a documentação da API em: ${BLUE}http://localhost:8000/docs${NC}"
echo -e "${BLUE}====================================================${NC}"
echo -e "Pressione [CTRL+C] para encerrar ambos os servidores."

# Aguardar qualquer sinal de interrupção para matar os dois processos
trap "echo -e '\n${BLUE}Encerrando servidores...${NC}'; kill $BACKEND_PID $FRONTEND_PID; exit" SIGINT SIGTERM
wait
