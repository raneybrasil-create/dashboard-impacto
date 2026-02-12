import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(layout="wide")

st.title("Dashboard Geomarketing - Impacto Brasil")

uploaded_file = st.file_uploader("Carregue a Base Impacto", type=["xlsx","xls"])

if uploaded_file:
    df = pd.read_excel(uploaded_file)
    df.columns = df.columns.str.strip().str.lower()

    col_estado = [c for c in df.columns if "uf" in c or "estado" in c][0]
    col_valor = [c for c in df.columns if "valor" in c][0]
    col_situacao = [c for c in df.columns if "situ" in c or "status" in c][0]

    df[col_situacao] = df[col_situacao].astype(str)

    total_base = len(df)
    receita_total = df[col_valor].sum()
    ticket_medio = df[col_valor].mean()

    negativados = df[df[col_situacao].str.lower().str.contains("neg", na=False)]
    indice_inad = (len(negativados) / total_base) * 100 if total_base > 0 else 0

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Base Total", total_base)
    col2.metric("Receita Total", f"R$ {receita_total:,.2f}")
    col3.metric("Ticket Médio", f"R$ {ticket_medio:,.2f}")
    col4.metric("Inadimplência (%)", f"{indice_inad:.2f}%")

    estado_group = df.groupby(col_estado)[col_valor].sum().reset_index()

    fig_map = px.choropleth(
        estado_group,
        locations=col_estado,
        locationmode="BR-states",
        color=col_valor,
        scope="south america",
        title="Receita por Estado"
    )

    st.plotly_chart(fig_map, use_container_width=True)

else:
    st.info("Carregue a base para visualizar o dashboard.")
