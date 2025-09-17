import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px

# ---------------------------
# Configuração da página
# ---------------------------
st.set_page_config(page_title="📊 Dashboard Interativo", layout="wide")

st.title("📊 Dashboard de Planilhas com Análises Visuais")

# ---------------------------
# Upload da planilha
# ---------------------------
uploaded_file = st.file_uploader("📂 Carregue sua planilha (CSV ou Excel)", type=["csv", "xlsx"])

if uploaded_file is not None:
    # Leitura da planilha
    if uploaded_file.name.endswith(".csv"):
        data = pd.read_csv(uploaded_file)
    else:
        data = pd.read_excel(uploaded_file)

    # ---------------------------
    # Mostrar dados brutos
    # ---------------------------
    st.subheader("📋 Dados Carregados")
    st.markdown("Aqui você vê a tabela completa carregada da planilha escolhida.")
    st.dataframe(data, use_container_width=True)

    # ---------------------------
    # Filtros dinâmicos
    # ---------------------------
    st.subheader("🔍 Filtros Dinâmicos")
    st.markdown("Use os filtros abaixo para visualizar apenas registros específicos da sua base de dados.")

    col1, col2 = st.columns(2)

    with col1:
        coluna = st.selectbox("Escolha uma coluna para filtrar:", data.columns)
    with col2:
        valor = st.selectbox("Escolha um valor:", data[coluna].unique())

    df_filtrado = data[data[coluna] == valor]
    st.write(f"✅ Mostrando dados onde **{coluna} = {valor}**")
    st.dataframe(df_filtrado, use_container_width=True)

    # ---------------------------
    # Estatísticas descritivas (apenas dados filtrados)
    # ---------------------------
    st.subheader("📈 Estatísticas Descritivas")
    st.markdown("Resumo estatístico das variáveis numéricas com base no filtro aplicado.")
    st.write(df_filtrado.describe())

    # ---------------------------
    # Gráficos
    # ---------------------------
    st.subheader("📊 Visualizações")
    st.markdown("Aqui você encontra gráficos interativos que ajudam a entender melhor os dados da sua planilha.")

    colunas_numericas = df_filtrado.select_dtypes(include="number").columns.tolist()
    colunas_categoricas = df_filtrado.select_dtypes(exclude="number").columns.tolist()

    # Gráfico de barras para categóricas
    if len(colunas_categoricas) > 0:
        st.markdown("### 📌 Distribuição de valores (Barras)")
        st.markdown("Mostra quantas vezes cada categoria aparece na base filtrada.")
        cat_col = st.selectbox("Selecione uma coluna categórica:", colunas_categoricas)
        fig = px.bar(df_filtrado[cat_col].value_counts().reset_index(),
                     x="index", y=cat_col, labels={"index": cat_col, cat_col: "Contagem"})
        st.plotly_chart(fig, use_container_width=True)

    # Histograma para numéricas
    if len(colunas_numericas) > 0:
        st.markdown("### 📌 Distribuição Numérica (Histograma)")
        st.markdown("Mostra como os valores numéricos estão distribuídos dentro da base filtrada.")
        num_col = st.selectbox("Selecione uma coluna numérica:", colunas_numericas)
        fig2 = px.histogram(df_filtrado, x=num_col, nbins=30, title=f"Distribuição de {num_col}")
        st.plotly_chart(fig2, use_container_width=True)

    # Gráfico de pizza (para categóricas)
    if len(colunas_categoricas) > 0:
        st.markdown("### 📌 Distribuição Percentual (Pizza)")
        st.markdown("Exibe a proporção de cada categoria em formato de pizza.")
        pie_col = st.selectbox("Selecione uma coluna para pizza:", colunas_categoricas)
        fig3 = px.pie(df_filtrado, names=pie_col, title=f"Distribuição percentual de {pie_col}")
        st.plotly_chart(fig3, use_container_width=True)

    # Matriz de correlação
    if len(colunas_numericas) > 1:
        st.markdown("### 📌 Matriz de Correlação")
        st.markdown("Mostra a relação entre as variáveis numéricas (quanto mais próximo de 1 ou -1, maior a correlação).")
        corr = df_filtrado.corr(numeric_only=True)
        fig4, ax = plt.subplots(figsize=(10, 6))
        sns.heatmap(corr, annot=True, cmap="coolwarm", ax=ax)
        st.pyplot(fig4)

    # Scatter plot interativo
    if len(colunas_numericas) >= 2:
        st.markdown("### 📌 Relação entre Variáveis (Dispersão)")
        st.markdown("Permite comparar duas variáveis numéricas e identificar padrões entre elas.")
        x_axis = st.selectbox("Eixo X:", colunas_numericas, index=0)
        y_axis = st.selectbox("Eixo Y:", colunas_numericas, index=1)
        color_axis = st.selectbox("Colorir por:", [None] + colunas_categoricas + colunas_numericas)

        fig5 = px.scatter(df_filtrado, x=x_axis, y=y_axis, color=color_axis,
                          title=f"Dispersão: {x_axis} x {y_axis}")
        st.plotly_chart(fig5, use_container_width=True)

else:
    st.info("⬆️ Faça upload de uma planilha CSV ou Excel para começar.")
 