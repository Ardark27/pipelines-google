import numpy as np
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Pipeline Google - Demo", page_icon="🚀")

st.title("🚀 App de ejemplo en Cloud Run")
st.write("App sencilla en Streamlit desplegada en Google Cloud Run desde el repositorio.")

nombre = st.text_input("¿Cómo te llamas?", "MIAX")
st.write(f"¡Hola, **{nombre}**! 👋")

st.subheader("Serie aleatoria")
n = st.slider("Número de puntos", 10, 500, 100)
semilla = st.number_input("Semilla", value=42, step=1)

rng = np.random.default_rng(int(semilla))
df = pd.DataFrame({"precio": 100 + rng.standard_normal(n).cumsum()})
st.line_chart(df)

col1, col2, col3 = st.columns(3)
col1.metric("Último", f"{df['precio'].iloc[-1]:.2f}")
col2.metric("Máximo", f"{df['precio'].max():.2f}")
col3.metric("Mínimo", f"{df['precio'].min():.2f}")
