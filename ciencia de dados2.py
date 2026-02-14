import streamlit as st
import pandas as pd
import os
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, r2_score

from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.pagesizes import A4

st.set_page_config(page_title="Sistema Inteligente de Previsão", layout="wide")

st.title("📊 Sistema Inteligente de Previsão de Vendas")

arquivo = st.file_uploader("Envie o Excel do Cliente", type=["xlsx"])

if arquivo:

    df = pd.read_excel(arquivo)
    df.columns = df.columns.str.strip()

    st.subheader("📋 Dados carregados")
    st.dataframe(df)

    # =========================
    # DEFINIR X e y AUTOMÁTICO
    # =========================
    y = df.iloc[:, -1]
    X = df.select_dtypes(include=["int64", "float64"]).iloc[:, :-1]

    # =========================
    # TREINAR MODELO
    # =========================
    X_treino, X_teste, y_treino, y_teste = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    modelo = LinearRegression()
    modelo.fit(X_treino, y_treino)

    previsoes = modelo.predict(X_teste)

    mae = mean_absolute_error(y_teste, previsoes)
    r2 = r2_score(y_teste, previsoes)

    st.subheader("📈 Métricas do Modelo")
    st.write(f"**Erro Médio Absoluto:** R$ {mae:,.2f}")
    st.write(f"**R²:** {r2:.2f}")

    # =========================
    # PREVISÃO PRÓXIMA LINHA
    # =========================
    ultima_linha = X.iloc[[-1]]
    previsao_futura = modelo.predict(ultima_linha)[0]

    st.subheader("🔮 Previsão Automática")
    st.write(f"Previsão baseada na última entrada: **R$ {previsao_futura:,.2f}**")

    # =========================
    # GRÁFICO
    # =========================
    st.subheader("📊 Gráfico")
    st.line_chart(df)

    # =========================
    # GERAR PDF
    # =========================
    if st.button("📄 Gerar Relatório em PDF"):

        file_path = "Relatorio_Cliente.pdf"
        doc = SimpleDocTemplate(file_path, pagesize=A4)
        elements = []
        styles = getSampleStyleSheet()

        elements.append(Paragraph("RELATÓRIO AUTOMÁTICO DE ANÁLISE", styles["Heading1"]))
        elements.append(Spacer(1, 12))

        texto = f"""
        O modelo foi treinado automaticamente com os dados enviados.

        Erro Médio Absoluto: R$ {mae:,.2f}
        R²: {r2:.2f}
        Previsão baseada na última entrada: R$ {previsao_futura:,.2f}

        Este relatório foi gerado automaticamente pelo sistema.
        """

        elements.append(Paragraph(texto, styles["BodyText"]))
        elements.append(Spacer(1, 20))

        tabela = Table([
            ["Indicador", "Valor"],
            ["MAE", f"R$ {mae:,.2f}"],
            ["R²", f"{r2:.2f}"],
            ["Previsão", f"R$ {previsao_futura:,.2f}"],
        ], colWidths=[250, 150])

        tabela.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('GRID', (0,0), (-1,-1), 1, colors.black),
            ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
        ]))

        elements.append(tabela)

        doc.build(elements)

        with open(file_path, "rb") as f:
            st.download_button(
                label="⬇️ Baixar PDF",
                data=f,
                file_name="Relatorio_Cliente.pdf",
                mime="application/pdf"
            )

        st.success("Relatório gerado com sucesso!")

