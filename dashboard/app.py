import redis
import streamlit as st
from collections import Counter
import pandas as pd
import time

# Conexión a Redis
r = redis.Redis(host='redis', port=6379)

# Configuración de la página
st.set_page_config(
    page_title="Recolector de Datos de GitHub",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
    <style>
    #MainMenu {visibility: hidden;}
    header {visibility: hidden;}
    footer {visibility: hidden;}
    </style>
""", unsafe_allow_html=True)

st.title("Identificador de palabras más utilizadas en GitHub")

# Contador en memoria
counter = Counter()

# Control desde sidebar
TOP_N = st.sidebar.slider("Top N palabras", 5, 25, 10)

# Placeholder para actualizar en vivo
placeholder = st.empty()

while True:
    # Consumir palabra desde Redis
    word = r.rpop("words")

    if word:
        word = word.decode("utf-8")
        counter[word] += 1

    # Obtener top palabras
    top_words = counter.most_common(TOP_N)

    with placeholder.container():
        st.subheader("Ranking en tiempo real")

        if top_words:
            words = [w for w, _ in top_words]
            counts = [c for _, c in top_words]

            df = pd.DataFrame({
                "palabra": words,
                "frecuencia": counts
            })

            df = df.set_index("palabra")

            # Gráfico
            st.bar_chart(df.sort_values("frecuencia", ascending=False))

            # Tabla 
            st.write("Detalle:")
            st.dataframe(df)

        else:
            st.write("Esperando datos...")

    time.sleep(1)
