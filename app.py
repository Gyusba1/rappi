
import streamlit as st
from utils.data_loader import load_data
from dashboard.dashboard import render_dashboard
from chatbot.chatbot import render_chatbot

st.set_page_config(
    page_title="Rappi",
    layout="wide"
)

st.title("Disponibilidad de tiendas")
st.caption("Análisis de métricas históricas de disponibilidad")

with st.sidebar:
    st.header("Datos")
    uploaded_files = st.file_uploader(
        "Carga tus archivos CSV",
        type=["csv"],
        accept_multiple_files=True
    )

    st.divider()

    st.header("Chatbot")
    api_key = st.text_input(
        "Clave API de OpenAI",
        type="password",
        help="No subir a git"
    )

data = load_data(uploaded_files)

if data.empty:
    st.warning("Carga uno o varios archivos CSV para comenzar.")
    st.info(
        "El formato principal esperado contiene Plot name, "
        "metric (sf_metric), Value Prefix, Value Suffix y columnas de tiempo."
    )
    st.stop()

tab_dashboard, tab_chatbot = st.tabs(["Dashboard", "Chatbot"])

with tab_dashboard:
    render_dashboard(data)

with tab_chatbot:
    render_chatbot(data, api_key)
