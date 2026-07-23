import os
import random
import numpy as np
import pandas as pd
import plotly.express as px
import streamlit as st
from dotenv import load_dotenv
from sqlalchemy import create_engine

# Configuração da página
st.set_page_config(
    page_title="E-Commerce Executive Dashboard",
    page_icon="📊",
    layout="wide"
)

load_dotenv()

DB_USER = os.getenv("POSTGRES_USER", "postgres")
DB_PASS = os.getenv("POSTGRES_PASSWORD", "postgres123")
DB_HOST = os.getenv("POSTGRES_HOST", "localhost")
DB_PORT = os.getenv("POSTGRES_PORT", "5433")
DB_NAME = os.getenv("POSTGRES_DB", "lakehouse_db")

# --- MOCK DATA GENERATORS ---
def gerar_dados_gold_mock():
    """Gera dados sintéticos da camada Gold quando nem o CSV nem o Postgres estiverem disponíveis."""
    np.random.seed(42)
    categorias = ["Eletrônicos", "Acessórios", "Móveis"]
    produtos = {
        "Eletrônicos": ["Notebook Gamer", "Smartphone 5G"],
        "Acessórios": ["Teclado Mecânico", "Mouse Sem Fio"],
        "Móveis": ["Cadeira Ergonômica"]
    }
    estados = ["SP", "RJ", "MG", "PR", "RS"]
    meses = ["January", "February", "March", "April", "May", "June"]
    
    registros = []
    for i in range(1, 61):
        cat = random.choice(categorias)
        prod = random.choice(produtos[cat])
        val = random.uniform(150, 4500)
        registros.append({
            "id_venda": 1000 + i,
            "quantidade": random.randint(1, 3),
            "valor_total": round(val, 2),
            "desconto": random.choice([0.0, 10.0, 50.0]),
            "forma_pagamento": random.choice(["Cartão de Crédito", "PIX", "Boleto"]),
            "status_pedido": "Concluído",
            "nome_cliente": f"Cliente Mock {i}",
            "estado": random.choice(estados),
            "nome_produto": prod,
            "categoria_produto": cat,
            "data_venda": "2026-03-15",
            "ano": 2026,
            "nome_mes": random.choice(meses),
            "dia_semana": "Monday"
        })
    return pd.DataFrame(registros)

def gerar_predicoes_churn_mock():
    """Gera dados sintéticos de Churn quando nenhum arquivo de predicoes for encontrado."""
    np.random.seed(42)
    registros = []
    for i in range(1, 15):
        prob = round(random.uniform(0.1, 0.95), 2)
        registros.append({
            "id_cliente": 100 + i,
            "recencia_dias": random.randint(5, 120),
            "frequencia_compras": random.randint(1, 10),
            "total_gasto": round(random.uniform(300, 8000), 2),
            "probabilidade_churn": prob
        })
    return pd.DataFrame(registros)

# --- FUNÇÕES DE CARREGAMENTO INTELIGENTE ---
@st.cache_data
def carregar_dados_gold():
    """Lê os dados da Gold: tenta CSV local primeiro, depois Postgres, depois Mock."""
    # 1. Tenta CSV local do Projeto 3
    caminhos_csv = [
        "data/vendas_gold_dashboard.csv",
        "../ecommerce-medallion-lakehouse/data/vendas_gold_dashboard.csv"
    ]
    for caminho in caminhos_csv:
        if os.path.exists(caminho):
            return pd.read_csv(caminho), False  # Retorna dados reais e usou_mock=False

    # 2. Tenta PostgreSQL
    try:
        DATABASE_URL = f"postgresql://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
        engine = create_engine(DATABASE_URL, connect_args={'connect_timeout': 2})
        query = """
        SELECT 
            f.id_venda, f.quantidade, f.valor_total, f.desconto, f.forma_pagamento, f.status_pedido,
            c.nome_cliente, c.estado_cliente AS estado, p.nome_produto, p.categoria_produto,
            t.data AS data_venda, t.ano, t.nome_mes, t.dia_semana
        FROM gold.fato_vendas f
        JOIN gold.dim_cliente c ON f.id_cliente = c.id_cliente
        JOIN gold.dim_produto p ON f.id_produto = p.id_produto
        JOIN gold.dim_tempo t ON f.data_key = t.data;
        """
        df = pd.read_sql(query, engine)
        if not df.empty:
            return df, False
    except Exception:
        pass

    # 3. Fallback para Mock
    return gerar_dados_gold_mock(), True

@st.cache_data
def carregar_predicoes_churn():
    """Lê predições de churn: tenta CSV local primeiro, depois Postgres, depois Mock."""
    caminhos = [
        "data/predicoes_churn_clientes.csv",
        "../commerce-ml-churn-recommendation/data/predicoes_churn_clientes.csv",
        "../../commerce-ml-churn-recommendation/data/predicoes_churn_clientes.csv"
    ]
    for c in caminhos:
        if os.path.exists(c):
            return pd.read_csv(c)

    # Tenta Banco
    try:
        DATABASE_URL = f"postgresql://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
        engine = create_engine(DATABASE_URL, connect_args={'connect_timeout': 2})
        df = pd.read_sql("SELECT * FROM gold.predicoes_churn;", engine)
        if not df.empty:
            return df
    except Exception:
        pass

    return gerar_predicoes_churn_mock()

# --- INTERFACE PRINCIPAL ---
df_gold, usou_mock = carregar_dados_gold()
df_churn = carregar_predicoes_churn()

st.title("🚀 E-Commerce Executive Analytics & ML Dashboard")
st.markdown("Visão integrada de **Vendas (Camada Gold)** e **Inteligência Preditiva (Machine Learning)**.")

if usou_mock:
    st.warning("⚠️ **Aviso:** Dados locais não encontrados e conexão com o Postgres ausente. Rodando com **Dados Demonstrativos (Mock)**.")

# --- FILTROS LATERAIS ---
st.sidebar.header("🎯 Filtros Analíticos")

col_cat = 'categoria_produto' if 'categoria_produto' in df_gold.columns else df_gold.columns[0]
opcoes_cat = df_gold[col_cat].unique()

categorias_selecionadas = st.sidebar.multiselect(
    "Selecione as Categorias:",
    options=opcoes_cat,
    default=opcoes_cat
)

df_filtrado = df_gold[df_gold[col_cat].isin(categorias_selecionadas)]

# --- KPIS PRINCIPAIS ---
st.markdown("---")
col1, col2, col3, col4 = st.columns(4)

faturamento_total = df_filtrado['valor_total'].sum()
total_pedidos = df_filtrado['id_venda'].nunique()
ticket_medio = faturamento_total / total_pedidos if total_pedidos > 0 else 0
desconto_medio = df_filtrado['desconto'].mean()

col1.metric("Faturamento Total", f"R$ {faturamento_total:,.2f}")
col2.metric("Total de Pedidos", f"{total_pedidos:,}")
col3.metric("Ticket Médio", f"R$ {ticket_medio:,.2f}")
col4.metric("Desconto Médio", f"{desconto_medio:.1f}%")

# --- GRÁFICOS ANALÍTICOS ---
st.markdown("---")
tab1, tab2, tab3 = st.tabs(["📊 Visão Comercial & Vendas", "🌎 Análise Geográfica", "🤖 Alertas Preditivos (Churn)"])

with tab1:
    col_left, col_right = st.columns(2)
    with col_left:
        fig_cat = px.bar(
            df_filtrado.groupby(col_cat)['valor_total'].sum().reset_index(),
            x=col_cat, y='valor_total',
            title="Faturamento por Categoria de Produto",
            color='valor_total', color_continuous_scale='Viridis',
            labels={'valor_total': 'Faturamento (R$)', col_cat: 'Categoria'}
        )
        st.plotly_chart(fig_cat, use_container_width=True)
        
    with col_right:
        mes_col = 'nome_mes' if 'nome_mes' in df_filtrado.columns else 'data_venda'
        fig_temp = px.line(
            df_filtrado.groupby(mes_col, sort=False)['valor_total'].sum().reset_index(),
            x=mes_col, y='valor_total',
            title="Evolução Temporal do Faturamento",
            markers=True,
            labels={'valor_total': 'Faturamento (R$)', mes_col: 'Período'}
        )
        st.plotly_chart(fig_temp, use_container_width=True)

with tab2:
    est_col = 'estado' if 'estado' in df_filtrado.columns else 'estado_cliente'
    fig_geo = px.pie(
        df_filtrado.groupby(est_col)['valor_total'].sum().reset_index(),
        values='valor_total', names=est_col,
        title="Distribuição de Vendas por Estado (UF)",
        hole=0.4
    )
    st.plotly_chart(fig_geo, use_container_width=True)

with tab3:
    st.subheader("🚨 Painel de Retenção e Risco de Churn (ML)")
    col_m1, col_m2 = st.columns(2)
    
    prob_col = 'probabilidade_churn' if 'probabilidade_churn' in df_churn.columns else df_churn.columns[-1]
    clientes_alto_risco = df_churn[df_churn[prob_col] > 0.5]
    
    col_m1.metric("Clientes em Alto Risco de Churn", len(clientes_alto_risco))
    col_m2.metric("Percentual Médio da Base em Risco", f"{(len(clientes_alto_risco)/len(df_churn))*100:.1f}%")
    
    fig_churn = px.histogram(
        df_churn, x=prob_col, nbins=20,
        title="Distribuição do Risco de Churn na Base de Clientes",
        color_discrete_sequence=['crimson'],
        labels={prob_col: 'Probabilidade de Churn'}
    )
    st.plotly_chart(fig_churn, use_container_width=True)
    
    st.markdown("### 📋 Tabela de Ação Preditiva (Clientes em Risco)")
    st.dataframe(df_churn.sort_values(by=prob_col, ascending=False))