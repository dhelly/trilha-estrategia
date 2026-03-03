import json
import os
import pandas as pd
from fastapi import FastAPI, HTTPException, Body
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional

app = FastAPI(title="Gerenciador de Estudos Privado - TCU API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows all origins
    allow_credentials=True,
    allow_methods=["*"],  # Allows all methods
    allow_headers=["*"],  # Allows all headers
)

PRIVATE_DATA = "tarefas_privadas.jsonl"
PROGRESS_DATA = "meu_progresso_tcu.csv"

class Task(BaseModel):
    id: int
    materia: str
    trilha: str
    tipo: str
    descricao: str
    Status: str = "Pendente"
    Horas: float = 0.0

def load_tasks() -> pd.DataFrame:
    df_progresso = pd.DataFrame()
    if os.path.exists(PROGRESS_DATA):
        df_progresso = pd.read_csv(PROGRESS_DATA)
        
    df_tarefas = pd.DataFrame()
    if os.path.exists(PRIVATE_DATA):
        with open(PRIVATE_DATA, 'r', encoding='utf-8') as f:
            data = [json.loads(line) for line in f]
        df_tarefas = pd.DataFrame(data)
        
    if df_tarefas.empty:
        return df_tarefas

    if 'Status' not in df_tarefas.columns:
        df_tarefas['Status'] = "Pendente"
    if 'Horas' not in df_tarefas.columns:
        df_tarefas['Horas'] = 0.0
        
    if not df_progresso.empty:
        # Merge progress with original tasks
        for index, row in df_progresso.iterrows():
            task_id = row['id']
            if task_id in df_tarefas['id'].values:
                df_tarefas.loc[df_tarefas['id'] == task_id, 'Status'] = row['Status']
                df_tarefas.loc[df_tarefas['id'] == task_id, 'Horas'] = row['Horas']
                
    return df_tarefas

def save_progress(df: pd.DataFrame):
    df.to_csv(PROGRESS_DATA, index=False)

@app.get("/api/tasks", response_model=List[Task])
async def get_tasks():
    df = load_tasks()
    if df.empty:
        return []
    return df.to_dict('records')

class TaskUpdate(BaseModel):
    Status: Optional[str] = None
    Horas: Optional[float] = None

@app.put("/api/tasks/{task_id}", response_model=Task)
async def update_task(task_id: int, task_update: TaskUpdate):
    df = load_tasks()
    if df.empty or task_id not in df['id'].values:
        raise HTTPException(status_code=404, detail="Task not found")
        
    if task_update.Status is not None:
        df.loc[df['id'] == task_id, 'Status'] = task_update.Status
    if task_update.Horas is not None:
        df.loc[df['id'] == task_id, 'Horas'] = task_update.Horas
        
    save_progress(df)
    
    updated_task = df[df['id'] == task_id].iloc[0].to_dict()
    return updated_task

@app.get("/api/tasks/{task_id}/description")
async def get_task_description(task_id: int):
    # Try to find a markdown file for the task
    md_file = f"tarefas/task_{task_id}.md"
    if os.path.exists(md_file):
        with open(md_file, "r", encoding="utf-8") as f:
            content = f.read()
            return {"content": content, "source": "file"}
    
    # Fallback to the JSONL description
    df = load_tasks()
    if df.empty or task_id not in df['id'].values:
        raise HTTPException(status_code=404, detail="Task not found")
        
    task_desc = df[df['id'] == task_id].iloc[0]['descricao']
    return {"content": task_desc, "source": "jsonl"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)