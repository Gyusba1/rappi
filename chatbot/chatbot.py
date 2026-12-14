
import streamlit as st
import pandas as pd
from openai import OpenAI


def get_data_summary(data):
    summary = {
        "total_registros": len(data),
        "metricas": data["metric"].dropna().unique().tolist(),
        "fecha_inicial": str(data["timestamp"].min()),
        "fecha_final": str(data["timestamp"].max()),
        "promedios": data.groupby("metric")["value"].mean().to_dict(),
        "maximos": data.groupby("metric")["value"].max().to_dict(),
        "minimos": data.groupby("metric")["value"].min().to_dict()
    }

    return summary


def generate_response(question, data, api_key):
    summary = get_data_summary(data)

    client = OpenAI(api_key=api_key)

    prompt = f"""
    eres un asistente que responde preguntas sobre datos
    históricos de disponibilidad de tiendas.

    Utiliza únicamente la información proporcionada.

    Si no tienes información suficiente, indícalo.
    No inventes valores ni conclusiones.

    Resumen de los datos:
    {summary}

    Pregunta del usuario:
    {question}
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "Responde de forma clara y precisa."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.2
    )

    return response.choices[0].message.content


def render_chatbot(data, api_key):
    st.header("Consulta tus datos")

    st.write(
        "Realiza preguntas sobre las métricas y los registros "
        "de disponibilidad."
    )

    if not api_key:
        st.warning("Ingresa tu clave API de OpenAI en el menú lateral.")
        return

    if "messages" not in st.session_state:
        st.session_state.messages = []

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.write(message["content"])

    question = st.chat_input("Escribe tu pregunta...")

    if question:
        st.session_state.messages.append({
            "role": "user",
            "content": question
        })

        with st.chat_message("user"):
            st.write(question)

        try:
            with st.chat_message("assistant"):
                with st.spinner("Analizando los datos..."):
                    answer = generate_response(question, data, api_key)
                    st.write(answer)

            st.session_state.messages.append({
                "role": "assistant",
                "content": answer
            })

        except Exception as error:
            st.error(f"No se pudo generar la respuesta: {error}")
