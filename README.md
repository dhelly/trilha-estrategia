# Gerenciador de Estudos Privado - TCU

Este projeto é um gerenciador de estudos focado na Trilha Estratégica do TCU. Ele permite acompanhar o progresso das tarefas de estudo, marcando status e horas gastas, além de visualizar o detalhamento (markdown) de cada tarefa.

O projeto foi migrado de um protótipo em Streamlit para uma arquitetura com **FastAPI** (Backend) e **React + Vite** (Frontend).

## Tecnologias Utilizadas

- **Backend:** Python, FastAPI, Uvicorn, Pandas.
- **Frontend:** Node.js, React, Vite, TailwindCSS, React Markdown.

## Estrutura do Projeto

- `main.py`: Código do servidor FastAPI. Fornece recursos REST para listar tarefas e atualizar progresso.
- `tarefas_privadas.jsonl`: Base de dados inicial de tarefas detalhadas (trilha, matéria, tipo, descrição).
- `meu_progresso_tcu.csv`: Arquivo gerado de forma autônoma para persistir as atualizações de status e horas gastas pelo usuário.
- `frontend/`: Diretório contendo a aplicação React.

## Como Executar

O projeto requer a execução simultânea do backend e do frontend.

### 1. Rodando o Backend (FastAPI)

Certifique-se de ter o Python e o `uv` instalados. Na raiz do projeto, execute:

```bash
uv run uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

A API estará disponível em `http://localhost:8000`. Você pode acessar a documentação interativa em `http://localhost:8000/docs`.

### 2. Rodando o Frontend (React + Vite)

Certifique-se de ter o Node.js v20+ instalado (recomendado v24). Abra um novo terminal, navegue até a pasta `frontend` e instale as dependências:

```bash
cd frontend
npm install
```

Para iniciar o servidor de desenvolvimento:

```bash
npm run dev
```

Acesse a interface no seu navegador em: `http://localhost:5173`.

## Funcionalidades da Interface

- **Dashboard:** Visualização do progresso geral através de uma barra dinâmica indicando a porcentagem de tarefas já concluídas.
- **Gestão de Tarefas:** Alteração de status (Pendente, Em Execução, Concluído) e controle de horas gastas através dos botões de `+` e `-`.
- **Modo Leitura:** Modal integrado contendo o renderizador de Markdown para ler as instruções ou teoria relacionada sem perder o contexto da aplicação.
