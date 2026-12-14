
import streamlit as st
import plotly.express as px


def render_dashboard(data):
    st.header("Panel de disponibilidad")

    if data.empty:
        st.warning("No hay datos disponibles para mostrar.")
        return

    st.subheader("Filtros")

    metrics = sorted(data["metric"].dropna().unique().tolist())

    selected_metrics = st.multiselect(
        "Selecciona las métricas",
        options=metrics,
        default=metrics
    )

    filtered_data = data[
        data["metric"].isin(selected_metrics)
    ].copy()

    if filtered_data.empty:
        st.warning("No hay registros para los filtros seleccionados.")
        return

    total_records = len(filtered_data)
    total_metrics = filtered_data["metric"].nunique()
    total_files = filtered_data["archivo"].nunique()

    col1, col2, col3 = st.columns(3)

    col1.metric("Registros", f"{total_records:,}")
    col2.metric("Métricas", total_metrics)
    col3.metric("Archivos", total_files)

    st.divider()

    st.subheader("Evolución de las métricas")

    chart_data = (
        filtered_data
        .groupby(["timestamp", "metric"], as_index=False)["value"]
        .mean()
    )

    fig = px.line(
        chart_data,
        x="timestamp",
        y="value",
        color="metric",
        title="Comportamiento de las métricas a lo largo del tiempo",
        labels={
            "timestamp": "Fecha y hora",
            "value": "Valor",
            "metric": "Métrica"
        }
    )

    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Datos procesados")

    st.dataframe(
        filtered_data.sort_values("timestamp", ascending=False),
        use_container_width=True,
        hide_index=True
    )
