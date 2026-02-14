import streamlit as st
import os

st.set_page_config(page_title="Sistema Inteligente de Previsão", layout="wide")

st.title("📊 Sistema Inteligente de Previsão de Vendas")

st.sidebar.title("Navegação")

# Links para outras páginas
if st.sidebar.button("Abrir Ciência de Dados 2"):
    os.system("streamlit run ciencia\ de\ dados2.py")

st.sidebar.write("Selecione uma funcionalidade no menu acima.")