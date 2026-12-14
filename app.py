
import streamlit as st
from utils.data_loadre import load_data
from dashboard.dashboard import render_dashboard
from chatbot.chatbot import render_chatbot

st.set_page_config(
    page_title="Rappi",
    layout="wide"
)

st.title("Disponibilidad de tiendas")
st.caption("Análisis de métricas históricas de disponibilidad")

api_key = st.secrets.get("OPENAI_API_KEY", "")

data = load_data()

from pathlib import Path

st.write("Carpeta del proyecto:", Path.cwd())
st.write("Archivos encontrados:", list(Path("data").glob("*.csv")))
st.write("Registros procesados:", len(data))

if data.empty:
    st.warning("No se encontraron datos para mostrar.")
    st.stop()

tab_dashboard, tab_chatbot = st.tabs(["Dashboard", "Chatbot"])

with tab_dashboard:
    render_dashboard(data)

with tab_chatbot:
    render_chatbot(data, api_key)
