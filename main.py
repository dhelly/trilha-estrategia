import streamlit as st
import pandas as pd
import os

# Configuração da Página
st.set_page_config(page_title="TCU Auditor - Gestão de Estudos", layout="wide")

# Arquivo de persistência
DB_FILE = "progresso_tcu_auditor.csv"

# Dados Iniciais Detalhados da Trilha 00 (Fonte: PDF Estratégia)
tarefas_iniciais = [
    {"ID": "1", "Matéria": "Português", "Aula": "00", "Conteúdo": "Ortografia e Acentuação gráfica.", "Dica": "Atenção ao hiato e acentos diferenciais (tem/têm). [cite: 339]", "Link": "https://www.estrategiaconcursos.com.br/app/dashboard/cursos/219602/aulas/", "Status": "Pendente", "Horas": 0.0},
    {"ID": "2", "Matéria": "Dir. Administrativo", "Aula": "00", "Conteúdo": "Regime Jurídico e Princípios Expressos.", "Dica": "Focar no mnemônico LIMPE e no regime de direito público. [cite: 375, 385]", "Link": "https://www.estrategiaconcursos.com.br/app/dashboard/cursos/219629/aulas/", "Status": "Pendente", "Horas": 0.0},
    {"ID": "3", "Matéria": "AFO", "Aula": "00", "Conteúdo": "Instrumentos de planejamento: PPA e LDO.", "Dica": "PPA dura 4 anos mas não coincide com o mandato presidencial. [cite: 421]", "Link": "https://www.estrategiaconcursos.com.br/app/dashboard/cursos/219621/aulas", "Status": "Pendente", "Horas": 0.0},
    {"ID": "4", "Matéria": "Contab. Pública", "Aula": "00", "Conteúdo": "Conceito, campo de aplicação e objeto.", "Dica": "O objeto da CASP é o Patrimônio Público, não o orçamento. [cite: 482]", "Link": "https://www.estrategiaconcursos.com.br/app/dashboard/cursos/219620/aulas", "Status": "Pendente", "Horas": 0.0},
    {"ID": "5", "Matéria": "Análise de Dados", "Aula": "00", "Conteúdo": "Teoria da Informação e Ciclo de Vida (ETL).", "Dica": "Entenda a diferença entre conhecimento tácito e explícito. [cite: 498]", "Link": "https://www.estrategiaconcursos.com.br/app/dashboard/cursos/219616/aulas", "Status": "Pendente", "Horas": 0.0},
    {"ID": "6", "Matéria": "Auditoria Gov.", "Aula": "00", "Conteúdo": "Contextualização e Princípios Éticos.", "Dica": "Segurança razoável não é nível absoluto de segurança. [cite: 535, 536]", "Link": "https://www.estrategiaconcursos.com.br/app/dashboard/cursos/219618/aulas", "Status": "Pendente", "Horas": 0.0},
    {"ID": "7", "Matéria": "Matemática", "Aula": "00", "Conteúdo": "Frações e Dízimas Periódicas.", "Dica": "A preposição 'de' em frações indica multiplicação. [cite: 576]", "Link": "https://www.estrategiaconcursos.com.br/app/dashboard/cursos/219608/aulas/", "Status": "Pendente", "Horas": 0.0},
    {"ID": "8", "Matéria": "Português", "Aula": "00", "Conteúdo": "Resolução de Exercícios (Questões Pares).", "Dica": "Técnica de estudo: resolva sem revisar para testar a base. ", "Link": "https://www.estrategiaconcursos.com.br/app/dashboard/cursos/219602/aulas/", "Status": "Pendente", "Horas": 0.0},
    {"ID": "9", "Matéria": "Dir. Administrativo", "Aula": "00", "Conteúdo": "Princípios Implícitos e Jurisprudência.", "Dica": "Estude a Autotutela (Súmula 473 do STF). [cite: 621]", "Link": "https://www.estrategiaconcursos.com.br/app/dashboard/cursos/219629/aulas/", "Status": "Pendente", "Horas": 0.0},
    {"ID": "10", "Matéria": "AFO", "Aula": "00", "Conteúdo": "Lei Orçamentária Anual (LOA) e Princípio da Exclusividade.", "Dica": "A LOA compreende os orçamentos Fiscal, Seguridade e Investimento. [cite: 657]", "Link": "https://www.estrategiaconcursos.com.br/app/dashboard/cursos/219621/aulas", "Status": "Pendente", "Horas": 0.0},
]

def carregar_dados():
    if os.path.exists(DB_FILE):
        return pd.read_csv(DB_FILE, dtype={'ID': str})
    return pd.DataFrame(tarefas_iniciais)

def salvar_dados(df_to_save):
    df_to_save.to_csv(DB_FILE, index=False)

df = carregar_dados()

# --- INTERFACE ---
st.title("🛡️ Painel de Estudos: Auditor TCU")
st.markdown(f"Bem-vinda de volta, **{st.session_state.get('user_name', 'Jaqueline')}**! Foco na sua meta de 25h semanais. [cite: 130]")

# Abas do Sistema
tab_checklist, tab_gestao = st.tabs(["✅ Meu Checklist", "⚙️ Gestão de Tarefas"])

with tab_checklist:
    col_a, col_b = st.columns([3, 1])
    
    with col_a:
        st.subheader("Trilha 00 - Auditor Federal de Controle Externo [cite: 117]")
        # Editor de dados para o checklist
        edited_df = st.data_editor(
            df,
            column_config={
                "Status": st.column_config.SelectboxColumn("Status", options=["Pendente", "Em Execução", "Concluído"]),
                "Link": st.column_config.LinkColumn("Acesso à Aula"),
                "Horas": st.column_config.NumberColumn("Horas Líquidas", min_value=0.0, max_value=10.0, step=0.5)
            },
            disabled=["ID", "Matéria", "Aula", "Conteúdo", "Dica"],
            hide_index=True,
            use_container_width=True,
            key="editor_checklist"
        )
        
        if st.button("Salvar Progresso Atual", type="primary"):
            salvar_dados(edited_df)
            st.success("Progresso atualizado!")
            st.rerun()

    with col_b:
        st.metric("Total de Horas", f"{df['Horas'].sum()}h / 25h")
        progresso = (len(df[df['Status'] == 'Concluído']) / len(df)) * 100
        st.progress(progresso / 100)
        st.write(f"Conclusão da Trilha: **{progresso:.1f}%**")
        st.info("**Dica Geral:** Evite resumos escritos; estude grifando o material. [cite: 126, 127]")

with tab_gestao:
    st.subheader("Gerenciar Banco de Tarefas")
    
    with st.expander("➕ Adicionar Nova Tarefa"):
        with st.form("nova_tarefa_form", clear_on_submit=True):
            c1, c2, c3 = st.columns(3)
            nova_id = str(len(df) + 1)
            materia = c1.text_input("Matéria")
            aula = c2.text_input("Aula (ex: 01)")
            tipo = c3.selectbox("Tipo", ["Teoria", "Exercícios", "Revisão"])
            conteudo = st.text_area("Descrição do Conteúdo")
            dica_prof = st.text_input("Dica do Professor/Mnemônico")
            link_aula = st.text_input("Link da Aula no Estratégia")
            
            if st.form_submit_button("Cadastrar Tarefa"):
                nova_linha = {
                    "ID": nova_id, "Matéria": materia, "Aula": aula, 
                    "Conteúdo": conteudo, "Dica": dica_prof, "Link": link_aula,
                    "Status": "Pendente", "Horas": 0.0
                }
                df = pd.concat([df, pd.DataFrame([nova_linha])], ignore_index=True)
                salvar_dados(df)
                st.success(f"Tarefa {materia} Aula {aula} adicionada!")
                st.rerun()

    st.divider()
    st.write("### 📖 Guia de Referência Rápida (Dicas do PDF)")
    for index, row in df.iterrows():
        with st.expander(f"Tarefa {row['ID']}: {row['Matéria']} - Aula {row['Aula']}"):
            st.write(f"**Conteúdo:** {row['Conteúdo']}")
            st.warning(f"💡 {row['Dica']}")
            st.link_button("Ir para o curso", row['Link'])