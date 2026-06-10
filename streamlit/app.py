import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta

# Page config
st.set_page_config(
    page_title="DataOps Intelligence Center",
    page_icon="❄️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for Premium Look
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700&display=swap');
    
    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }
    
    .main {
        background-color: #f8f9fb;
    }
    
    .stMetric {
        background-color: white;
        padding: 20px;
        border-radius: 12px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.05);
        border: 1px solid #eef2f6;
    }
    
    div[data-testid="stSidebar"] {
        background-color: #0b1426;
        color: white;
    }
    
    .stSidebar [data-testid="stMarkdownContainer"] p {
        color: #94a3b8;
    }
</style>
""", unsafe_allow_html=True)

# Sidebar Navigation
st.sidebar.title("DataOps Center")
st.sidebar.markdown("Cloud-Native ELT Pipeline")
page = st.sidebar.radio("Navigate", 
    ["Pipeline Status", "Data Lineage", "Model Explorer", "Test Results", "Source Freshness"])

# Mock Data for Visualization
if page == "Pipeline Status":
    st.header("Pipeline Status OVERVIEW")
    
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Airbyte Active Syncs", "4/4", "Healthy", delta_color="normal")
    col2.metric("dbt Build Status", "Success", "Last run 12m ago")
    col3.metric("Total Models", "24", "2 new")
    col4.metric("Test Pass Rate", "100%", "98 tests")

    st.subheader("Sync History (Last 24h)")
    sync_data = pd.DataFrame({
        "Source": ["Stripe", "SFDC", "Product", "Amplitude"],
        "Rows": [12400, 450, 450000, 180000],
        "Duration (s)": [45, 12, 120, 85],
        "Status": ["✅", "✅", "✅", "✅"]
    })
    st.table(sync_data)

    # Plotly Trend Chart
    df_trend = pd.DataFrame({
        "Day": pd.date_range(start="2024-12-01", periods=10),
        "Row Count": [1.2, 1.3, 1.1, 1.5, 1.4, 1.6, 1.8, 1.7, 1.9, 2.0]
    })
    fig = px.area(df_trend, x="Day", y="Row Count", title="Ingestion Volume (Millions / Day)")
    fig.update_layout(plot_bgcolor="white", paper_bgcolor="white")
    st.plotly_chart(fig, use_container_width=True)

elif page == "Data Lineage":
    st.header("Interactive Data Lineage")
    st.markdown("Visualizing dependency graph from RAW to MARTS layer.")
    
    # Plotly Network Graph Placeholder
    edge_x = [0, 1, 1, 2, 2, 3]
    edge_y = [0, 0.5, -0.5, 0.5, -0.5, 0]
    
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=edge_x, y=edge_y, mode='markers+text',
                 text=["RAW", "STG", "STG", "INT", "INT", "MART"],
                 marker=dict(size=40, color=['#cbd5e1', '#60a5fa', '#60a5fa', '#34d399', '#34d399', '#818cf8'])))
    st.plotly_chart(fig, use_container_width=True)

elif page == "Model Explorer":
    st.header("dbt Model Explorer")
    search = st.text_input("Search for a model...", "")
    
    models = pd.DataFrame({
        "Name": ["stg_stripe__payments", "int_mrr_movements", "fct_mrr_movements", "dim_customers"],
        "Layer": ["Staging", "Intermediate", "Marts", "Marts"],
        "Materialization": ["view", "ephemeral", "table", "incremental"],
        "Owner": ["DE Team", "DE Team", "Finance Analytics", "Core Data"],
        "SLA": ["99.9%", "99.9%", "99.5%", "99.9%"]
    })
    st.dataframe(models[models["Name"].str.contains(search, case=False)], use_container_width=True)

elif page == "Test Results":
    st.header("Quality Gates & Test Results")
    st.info("98 Tests passed. 0 Failures.")
    
    test_results = pd.DataFrame({
        "Model": ["fct_mrr_movements", "dim_customers", "stg_stripe__payments"],
        "Test Type": ["Contract", "Unique", "Not Null"],
        "Status": ["PASSED", "PASSED", "PASSED"],
        "Severity": ["Error", "Error", "Warn"]
    })
    st.table(test_results)

elif page == "Source Freshness":
    st.header("Source Freshness Monitoring")
    freshness = pd.DataFrame({
        "Source": ["Stripe", "Salesforce", "Product", "Amplitude"],
        "SLA (Max Lag)": ["6h", "24h", "15m", "1h"],
        "Actual Lag": ["12m", "4h", "2m", "8m"],
        "Status": ["Healthy", "Healthy", "Healthy", "Healthy"]
    })
    st.table(freshness)

st.sidebar.divider()
st.sidebar.caption("v1.0.0 | Production")
