# ==========================================================
# 🎓 AgentAI Edu – Tutor Inteligente de Estudos
# ==========================================================
# Login padrão: admin | senha: admin123
# ==========================================================

# app_edu.py
# AgentAI Edu — Tutor Inteligente de Estudos
# login padrão: admin | senha: admin123

import streamlit as st
import sqlite3
import os, time, shutil
import hashlib, binascii, hmac
from datetime import datetime
from crewai import Crew, Process
from edu_components import EduAgents, EduTasks
from edu_utils import load_markdown, save_markdown, convert_md_to_pdf, file_exists
from edu_tools import safe_float
from streamlit_option_menu import option_menu

# IMPORTA PÁGINAS
from page.projeto import render_projeto
from page.sobre import render_sobre

# Configs
DB_PATH = "users_edu.db"
OUTPUT_DIR = os.path.join(os.getcwd(), "edu_output")
os.makedirs(OUTPUT_DIR, exist_ok=True)

st.set_page_config(page_title="AgentAI Edu", page_icon="🧠", layout="wide")

with open('style.css') as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# --------- DB / login (mesma lógica do projeto modelo) ----------
def get_conn():
    return sqlite3.connect(DB_PATH, check_same_thread=False)

def init_db():
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            salt TEXT NOT NULL,
            role TEXT NOT NULL DEFAULT 'user',
            created_at TEXT NOT NULL
        )
    """)
    conn.commit()
    cur.execute("SELECT id FROM users WHERE username='admin'")
    if not cur.fetchone():
        pwd_hash, salt = hash_password('admin123')
        cur.execute(
            "INSERT INTO users (username, password_hash, salt, role, created_at) VALUES (?, ?, ?, ?, ?)",
            ('admin', pwd_hash, salt, 'admin', datetime.utcnow().isoformat())
        )
        conn.commit()
    conn.close()

def hash_password(password: str, salt: bytes = None):
    if salt is None:
        salt = os.urandom(16)
    dk = hashlib.pbkdf2_hmac('sha256', password.encode(), salt, 200000)
    return binascii.hexlify(dk).decode(), binascii.hexlify(salt).decode()

def verify_password(stored_hash_hex, stored_salt_hex, password_attempt):
    salt = binascii.unhexlify(stored_salt_hex)
    attempt_hash_hex, _ = hash_password(password_attempt, salt)
    return hmac.compare_digest(attempt_hash_hex, stored_hash_hex)

def authenticate_user(username, password):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT password_hash, salt, role FROM users WHERE username=?", (username,))
    row = cur.fetchone()
    conn.close()
    if not row:
        return False, "Usuário não encontrado", None
    stored_hash, stored_salt, role = row
    ok = verify_password(stored_hash, stored_salt, password)
    return (True, "Autenticado", role) if ok else (False, "Senha incorreta", None)

init_db()

# Session
if 'authenticated' not in st.session_state:
    st.session_state['authenticated'] = False
if 'login_flag' not in st.session_state:
    st.session_state['login_flag'] = False

# Login screen
if not st.session_state['authenticated']:
    st.title("🔐 AgentAI Edu — Acesso")
    with st.container():
        username = st.text_input("Usuário")
        password = st.text_input("Senha", type="password")
        submitted = st.button("Entrar")

        if submitted or st.session_state.get('login_flag', False):
            if not st.session_state.get('login_flag', False):
                with st.spinner("Verificando credenciais..."):
                    ok, msg, role = authenticate_user(username.strip(), password)
                    time.sleep(1.0)
                    if ok:
                        st.session_state['authenticated'] = True
                        st.session_state['username'] = username
                        st.session_state['role'] = role
                        st.session_state['login_flag'] = True
                        st.rerun()
                    else:
                        st.error(msg)
            else:
                st.session_state['login_flag'] = False
    st.stop()

# Sidebar / menu
st.sidebar.image("Img/logoAI.png", width=140)
st.sidebar.markdown(f"👋 Olá, **{st.session_state.username}**!")
if st.sidebar.button("🚪 Sair"):
    for key in ["authenticated","username","role","login_flag"]:
        st.session_state[key] = False if key == "authenticated" else ""
    st.rerun()

selected = option_menu(
    menu_title=None,
    options=["Aplicativo", "Projeto", "Sobre"],
    icons=["book","book-half","info-circle"],
    orientation="horizontal",
     styles={
        "container": {"background-color": "#0b5cff", "border-radius": "8px"},
        "icon": {"color": "white", "font-size": "18px"},
        "nav-link": {"color": "white", "font-size": "15px", "padding": "8px 18px"},
        "nav-link-selected": {"background-color": "#053a9b", "font-weight": "bold", "color": "white"},
    },
)

# ==========================================================
# ROTEAMENTO PRINCIPAL
# ==========================================================
if selected == "Projeto":
    render_projeto()

elif selected == "Sobre":
    render_sobre()

else:
    # Main app
    st.title("🧠 AgentAI Edu — Tutor Inteligente")
    st.markdown("Digite um tema e gere um resumo + plano de estudos personalizado.")

    # form
    with st.form("form_edu"):
        tema = st.text_input("Tema / Assunto (ex.: 'Inteligência Artificial')")
        nivel = st.selectbox("Nível do assunto", ["Iniciante","Intermediário","Avançado"])
        tempo_disponivel = st.number_input("Horas disponíveis por semana", min_value=0.0, value=3.0)
        objetivo = st.text_area("Objetivo de estudo (curto prazo)")
        
        col1, col2 = st.columns(2)
        with col1:
            gerar = st.form_submit_button("🚀 Gerar Plano e Resumo")
        with col2:    
            limpar = st.form_submit_button("🧹 Limpar")

    # Clear outputs
    def clear_output_dir():
        for file in os.listdir(OUTPUT_DIR):
            path = os.path.join(OUTPUT_DIR, file)
            if os.path.isfile(path) and file.lower().endswith(('.md', '.pdf')):
                os.remove(path)

    if limpar:
        clear_output_dir()
        st.success("Limpo.")
        st.rerun()

    expected_files = {
        "resumo_tema.md": "resumo_tema.pdf",
        "plano_estudos.md": "plano_estudos.pdf",
        "quiz.md": "quiz.pdf"
    }

    if gerar:
        if not tema.strip():
            st.error("Informe o tema.")
        else:
            with st.spinner("Gerando com agentes..."):
                agents = EduAgents()
                tasks = EduTasks()

                # create agents
                explainer = agents.topic_explainer()
                quizgen = agents.quiz_generator()
                planner = agents.study_planner()
                tracker = agents.progress_tracker()

                profile = {
                    "tema": tema,
                    "nivel": nivel,
                    "tempo_semana": tempo_disponivel,
                    "objetivo": objetivo
                }

                # define tasks (order: explicar -> quiz -> plano -> progresso)
                t1 = tasks.explain_task(explainer, profile)
                t2 = tasks.quiz_task([t1], quizgen, profile)
                t3 = tasks.plan_task([t1, t2], planner, profile)
                t4 = tasks.track_task([t3], tracker, profile)

                crew = Crew(
                    agents=[explainer, quizgen, planner, tracker],
                    tasks=[t1,t2,t3,t4],
                    process=Process.sequential,
                    full_output=True,
                    verbose=True
                )

                try:
                    crew.kickoff()
                except Exception as e:
                    st.error(f"Erro ao executar agentes: {e}")

            # move & convert MDs (agents should write MDs in cwd)
            for md_name, pdf_name in expected_files.items():
                src = os.path.join(os.getcwd(), md_name)
                dst_md = os.path.join(OUTPUT_DIR, md_name)
                if os.path.exists(src):
                    try:
                        shutil.move(src, dst_md)
                    except Exception as e:
                        st.warning(f"Falha ao mover {md_name}: {e}")

            # Convert all MD -> PDF
            for md_name, pdf_name in expected_files.items():
                md_path = os.path.join(OUTPUT_DIR, md_name)
                pdf_path = os.path.join(OUTPUT_DIR, pdf_name)
                if os.path.exists(md_path):
                    ok = convert_md_to_pdf(md_path, pdf_path)
                    if not ok:
                        st.warning(f"Falha ao converter {md_name}.")
                else:
                    st.info(f"Atenção: {md_name} não foi gerado pelos agentes.")

            st.success("✅ Arquivos gerados.")

    # ==========================================================
    # TABS PARA EXIBIÇÃO DOS RELATÓRIOS
    # ==========================================================

    tab_resumo, tab_plano, tab_quiz, tab_downloads = st.tabs(
        ["📘 Resumo do Tema", "📅 Plano de Estudos", "🧠 Quiz", "📥 Downloads"]
    )

    # ------------------------ RESUMO ---------------------------
    with tab_resumo:
        st.subheader("📘 Resumo do Tema")

        resumo_md = os.path.join(OUTPUT_DIR, "resumo_tema.md")
        if os.path.exists(resumo_md):
            st.markdown(load_markdown(resumo_md), unsafe_allow_html=True)
        else:
            st.info("❗ Nenhum resumo foi gerado ainda.")

    # ------------------------ PLANO DE ESTUDOS ------------------
    with tab_plano:
        st.subheader("📅 Plano de Estudos")

        plano_md = os.path.join(OUTPUT_DIR, "plano_estudos.md")
        if os.path.exists(plano_md):
            st.markdown(load_markdown(plano_md), unsafe_allow_html=True)
        else:
            st.info("❗ Nenhum plano de estudos foi gerado ainda.")

    # ------------------------ QUIZ -------------------------------
    with tab_quiz:
        st.subheader("🧠 Quiz de Revisão")

        quiz_md = os.path.join(OUTPUT_DIR, "quiz.md")   # quiz está dentro do resumo (t2)
        if os.path.exists(quiz_md):
            st.markdown(load_markdown(quiz_md), unsafe_allow_html=True)
        else:
            st.info("❗ Nenhum quiz foi gerado ainda.")

    # ------------------------ DOWNLOADS --------------------------
    with tab_downloads:
        st.subheader("📥 Arquivos para Download")

        arquivos = [f for f in os.listdir(OUTPUT_DIR) if f.lower().endswith(".pdf")]

        if arquivos:
            for pdf in arquivos:
                pdf_path = os.path.join(OUTPUT_DIR, pdf)
                with open(pdf_path, "rb") as f:
                    pdf_bytes = f.read()
                st.download_button(
                    label=f"📄 Baixar {pdf}",
                    data=pdf_bytes,
                    file_name=pdf,
                    mime="application/pdf"
                )
        else:
            st.info("❗ Nenhum PDF gerado ainda.")


    st.markdown("---")
    st.info("🧭 Desenvolvido por Vinicius Meireles | AgentAI Edu 2025")