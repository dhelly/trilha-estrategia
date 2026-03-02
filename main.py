import streamlit as st
import pandas as pd
import os

# Configuração da Página
st.set_page_config(page_title="Gerenciador TCU - Trilha 00", layout="wide")

# Dados Iniciais da Trilha 00 (Baseado no PDF)
# Fontes: [cite: 322, 328, 370, 412, 455, 493, 520, 563, 595, 609, 653]
tarefas_iniciais = [
    {"ID": "01", "Matéria": "Português", "Tipo": "Teoria", "Conteúdo": "Aula 00: Ortografia e Acentuação completa.", "Status": "Pendente", "Horas": 0.0},
    {"ID": "02", "Matéria": "Dir. Administrativo", "Tipo": "Teoria", "Conteúdo": "Aula 00: Regime Jurídico até Princípios Expressos (LIMPE).", "Status": "Pendente", "Horas": 0.0},
    {"ID": "03", "Matéria": "AFO", "Tipo": "Teoria", "Conteúdo": "Aula 00: PPA e LDO na CF/88.", "Status": "Pendente", "Horas": 0.0},
    {"ID": "04", "Matéria": "Contab. Pública", "Tipo": "Teoria", "Conteúdo": "Aula 00: Conceitos iniciais até Objeto da Contabilidade.", "Status": "Pendente", "Horas": 0.0},
    {"ID": "05", "Matéria": "Análise de Dados", "Tipo": "Teoria", "Conteúdo": "Aula 00: Dado, Informação, Conhecimento e Inteligência + Questões.", "Status": "Pendente", "Horas": 0.0},
    {"ID": "06", "Matéria": "Auditoria Gov.", "Tipo": "Teoria", "Conteúdo": "Aula 00: Contextualização até Princípios Éticos + 10 questões.", "Status": "Pendente", "Horas": 0.0},
    {"ID": "07", "Matéria": "Matemática", "Tipo": "Teoria", "Conteúdo": "Aula 00: Frações até Dízima Periódica + 5 questões.", "Status": "Pendente", "Horas": 0.0},
    {"ID": "08", "Matéria": "Português", "Tipo": "Exercícios", "Conteúdo": "Resolução de todos os exercícios da Aula 00.", "Status": "Pendente", "Horas": 0.0},
    {"ID": "09", "Matéria": "Dir. Administrativo", "Tipo": "Teoria", "Conteúdo": "Aula 00: Princípios Implícitos até o final + 20 questões.", "Status": "Pendente", "Horas": 0.0},
    {"ID": "10", "Matéria": "AFO", "Tipo": "Teoria", "Conteúdo": "Aula 00: LOA na CF/88 até o final + 20 questões.", "Status": "Pendente", "Horas": 0.0},
]

# Gerenciamento de Dados (Persistência Simples em CSV)
DB_FILE = "progresso_estudos.csv"

def carregar_dados():
    if os.path.exists(DB_FILE):
        return pd.read_csv(DB_FILE, dtype={'ID': str})
    return pd.DataFrame(tarefas_iniciais)

def salvar_dados(df):
    df.to_csv(DB_FILE, index=False)

df = carregar_dados()

# --- INTERFACE ---
st.title("🎯 Auditor TCU - Controle de Estudo")
st.subheader("Trilha Estratégica 00 | Organizador: Gledson Arthur") # [cite: 35, 115]

# Sidebar - Filtros e Metas
st.sidebar.header("Configurações")
meta_horas = st.sidebar.number_input("Meta Semanal (Horas)", value=25.0) # [cite: 80, 130]
progresso_total = (len(df[df['Status'] == 'Concluído']) / len(df)) * 100

st.sidebar.metric("Progresso da Trilha 00", f"{progresso_total:.1f}%")
st.sidebar.progress(progresso_total / 100)

# Dashboard Principal
col1, col2 = st.columns([2, 1])

with col1:
    st.markdown("### 📋 Checklist de Tarefas")
    # Tabela editável
    edited_df = st.data_editor(
        df,
        column_config={
            "Status": st.column_config.SelectboxColumn(
                "Status",
                options=["Pendente", "Em Execução", "Concluído"],
                required=True,
            ),
            "Horas": st.column_config.NumberColumn("Horas Líquidas", min_value=0, step=0.5)
        },
        disabled=["ID", "Matéria", "Tipo", "Conteúdo"],
        hide_index=True,
        use_container_width=True
    )

    if st.button("💾 Salvar Progresso"):
        salvar_dados(edited_df)
        st.success("Progresso salvo com sucesso!")
        st.rerun()

with col2:
    st.markdown("### 💡 Dicas da Trilha")
    st.info("""
    **Técnicas Recomendadas:**
    * **Evite resumos escritos:** Use grifos no material[cite: 126, 127].
    * **Videoaulas:** Apenas se tiver muita dificuldade no PDF[cite: 128, 206].
    * **Foco no Custo x Benefício:** Priorize o que mais cai[cite: 67, 78].
    """)
    
    total_horas = df['Horas'].sum()
    st.metric("Total de Horas Estudadas", f"{total_horas}h", f"{total_horas - meta_horas}h para a meta")

# Seção de Links Rápidos
st.divider()
st.markdown("### 🔗 Acesso Rápido")
links = {
    "Telegram da Comunidade": "https://t.me/+kzjopCnYsHs5ZTNh", # [cite: 86]
    "Área do Aluno Estratégia": "https://www.estrategiaconcursos.com.br/app/dashboard"
}
cols = st.columns(len(links))
for i, (nome, url) in enumerate(links.items()):
    cols[i].link_button(nome, url)