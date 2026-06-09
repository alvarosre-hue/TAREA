
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from io import StringIO

st.set_page_config(page_title="Bank Marketing EDA", layout="wide")

class DataAnalyzer:
    def __init__(self, df):
        self.df = df

    def classify_variables(self):
        num = self.df.select_dtypes(include=['int64','float64']).columns.tolist()
        cat = self.df.select_dtypes(include=['object']).columns.tolist()
        return num, cat

    def descriptive_stats(self):
        return self.df.describe()

st.sidebar.title("Menú")
page = st.sidebar.radio("Seleccione módulo", ["Home", "Carga Dataset", "EDA"])

st.title("Análisis Exploratorio - Bank Marketing")

if page == "Home":
    st.header("Proyecto EDA - Bank Marketing")
    st.write("Autor: Completar")
    st.write("Especialización Python for Analytics - 2026")
    st.write("Objetivo: Analizar factores relacionados con la aceptación de campañas de marketing.")

elif page == "Carga Dataset":
    file = st.file_uploader("Suba el CSV", type=["csv"])
    if file:
        df = pd.read_csv(file, sep=';')
        st.session_state['df'] = df
        st.dataframe(df.head())
        st.write(f"Filas: {df.shape[0]} | Columnas: {df.shape[1]}")

elif page == "EDA":
    if 'df' not in st.session_state:
        st.warning("Cargue primero el dataset.")
    else:
        df = st.session_state['df']
        analyzer = DataAnalyzer(df)

        tabs = st.tabs([f"Ítem {i}" for i in range(1,11)])

        with tabs[0]:
            buffer = StringIO()
            df.info(buf=buffer)
            st.text(buffer.getvalue())
            st.write(df.isnull().sum())

        with tabs[1]:
            num, cat = analyzer.classify_variables()
            c1, c2 = st.columns(2)
            c1.write(num)
            c2.write(cat)

        with tabs[2]:
            st.dataframe(analyzer.descriptive_stats())

        with tabs[3]:
            st.write(df.isnull().sum())

        with tabs[4]:
            num, _ = analyzer.classify_variables()
            col = st.selectbox("Variable numérica", num)
            fig, ax = plt.subplots()
            sns.histplot(df[col], kde=True, ax=ax)
            st.pyplot(fig)

        with tabs[5]:
            _, cat = analyzer.classify_variables()
            col = st.selectbox("Variable categórica", cat)
            st.bar_chart(df[col].value_counts())

        with tabs[6]:
            num, _ = analyzer.classify_variables()
            col = st.selectbox("Numérica vs y", [c for c in num if c!='y'])
            fig, ax = plt.subplots()
            sns.boxplot(data=df, x='y', y=col, ax=ax)
            st.pyplot(fig)

        with tabs[7]:
            _, cat = analyzer.classify_variables()
            col = st.selectbox("Categórica vs y", [c for c in cat if c!='y'])
            st.dataframe(pd.crosstab(df[col], df['y']))

        with tabs[8]:
            cols = st.multiselect("Variables", df.columns.tolist(), default=df.columns[:3])
            st.dataframe(df[cols].head())

        with tabs[9]:
            st.write("""
            1. La duración del contacto influye en la aceptación.
            2. Algunos canales muestran mejor desempeño.
            3. Existen diferencias según nivel educativo.
            4. Campañas repetidas no siempre mejoran resultados.
            5. Los insights apoyan decisiones comerciales.
            """)
