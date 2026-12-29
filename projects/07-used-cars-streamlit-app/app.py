"""Panel interactivo de anuncios de vehículos usados en Estados Unidos.

Ejecutar desde esta carpeta:  streamlit run app.py
"""
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

DATA_PATH = Path(__file__).parent / "data" / "vehicles_us.csv"

st.set_page_config(page_title="Vehículos usados", layout="wide")


@st.cache_data
def load_data(path: Path) -> pd.DataFrame:
    """Lee los anuncios y prepara las columnas que usa el panel."""
    data = pd.read_csv(path, parse_dates=["date_posted"])
    data["manufacturer"] = data["model"].str.split().str[0]
    data["is_4wd"] = data["is_4wd"].fillna(0).astype(bool)
    return data


cars = load_data(DATA_PATH)

st.title("Análisis de anuncios de vehículos usados")
st.caption(
    f"{len(cars):,} anuncios publicados entre {cars['date_posted'].min():%d/%m/%Y} "
    f"y {cars['date_posted'].max():%d/%m/%Y}. Usa los filtros de la izquierda para explorar."
)

# ---------------------------------------------------------------- filtros
st.sidebar.header("Filtros")

vehicle_types = st.sidebar.multiselect("Tipo de vehículo", sorted(cars["type"].unique()), placeholder="Todos")
conditions = st.sidebar.multiselect("Condición", sorted(cars["condition"].unique()), placeholder="Todas")

price_cap = int(cars["price"].quantile(0.99))
price_range = st.sidebar.slider("Precio (USD)", 0, price_cap, (0, price_cap), step=500)
st.sidebar.caption(f"El control llega hasta el percentil 99 ({price_cap:,} USD) para dejar fuera precios atípicos.")

filtered = cars[cars["price"].between(*price_range)]
if vehicle_types:
    filtered = filtered[filtered["type"].isin(vehicle_types)]
if conditions:
    filtered = filtered[filtered["condition"].isin(conditions)]

if filtered.empty:
    st.warning("Ningún anuncio cumple con los filtros seleccionados.")
    st.stop()

# ---------------------------------------------------------------- indicadores
col_ads, col_price, col_odometer, col_days = st.columns(4)
col_ads.metric("Anuncios", f"{len(filtered):,}")
col_price.metric("Precio mediano", f"${filtered['price'].median():,.0f}")
col_odometer.metric("Millaje mediano", f"{filtered['odometer'].median() / 1000:,.0f} mil mi")
col_days.metric("Días en venta (mediana)", f"{filtered['days_listed'].median():.0f}")

# El millaje tiene una cola larga de valores extremos: los gráficos se limitan al percentil 99.
odometer_cap = cars["odometer"].quantile(0.99)

# ---------------------------------------------------------------- gráficos
show_histogram = st.checkbox("Mostrar histograma del millaje", value=True)
if show_histogram:
    fig_histogram = px.histogram(
        filtered[filtered["odometer"] <= odometer_cap],
        x="odometer",
        nbins=50,
        title="Distribución del millaje",
        labels={"odometer": "Millaje (millas)"},
        color_discrete_sequence=["darkcyan"],
    )
    fig_histogram.update_layout(yaxis_title="Número de anuncios", bargap=0.1, template="plotly_white")
    st.plotly_chart(fig_histogram, use_container_width=True)
    st.caption(f"Se omiten los anuncios con más de {odometer_cap:,.0f} millas (1 % más alto).")

show_scatter = st.checkbox("Mostrar relación entre millaje y precio", value=True)
if show_scatter:
    sample = filtered[filtered["odometer"] <= odometer_cap]
    sample = sample.sample(min(len(sample), 5000), random_state=42)
    fig_scatter = px.scatter(
        sample,
        x="odometer",
        y="price",
        color="condition",
        opacity=0.5,
        title=f"Millaje y precio ({len(sample):,} anuncios de muestra)",
        labels={"odometer": "Millaje (millas)", "price": "Precio (USD)", "condition": "Condición"},
        hover_data=["model", "model_year"],
    )
    fig_scatter.update_layout(template="plotly_white")
    st.plotly_chart(fig_scatter, use_container_width=True)

show_types = st.checkbox("Mostrar precio mediano por tipo de vehículo")
if show_types:
    by_type = (
        filtered.groupby("type")["price"].agg(precio_mediano="median", anuncios="count")
        .sort_values("precio_mediano", ascending=False)
        .reset_index()
    )
    fig_types = px.bar(
        by_type,
        x="type",
        y="precio_mediano",
        hover_data=["anuncios"],
        title="Precio mediano por tipo de vehículo",
        labels={"type": "Tipo", "precio_mediano": "Precio mediano (USD)", "anuncios": "Anuncios"},
        color_discrete_sequence=["indianred"],
    )
    fig_types.update_layout(template="plotly_white")
    st.plotly_chart(fig_types, use_container_width=True)

with st.expander("Ver los datos filtrados"):
    st.dataframe(filtered.drop(columns=["manufacturer"]).head(500), use_container_width=True)
    st.caption("Se muestran como máximo 500 filas.")
