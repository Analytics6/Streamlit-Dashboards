import streamlit as st
from utils.page_helpers import load_superstore_data, display_metrics
from utils.kpis import calc_kpis, top_bottom_summary
from utils.charts import line_chart, bar_chart, scatter_chart

st.set_page_config(
    page_title="Superstore Sales Analytics",
    page_icon=":bar_chart:",
    layout="wide",
)

st.title("Superstore Sales Analytics Dashboard")
st.markdown(
    "Use the sidebar navigation and filters to explore sales, profit, customer, and product insights across the Superstore dataset."
)

with st.expander("Dataset and instructions"):
    st.write(
        "Place your CSV file at `superstore_dashboard/data/sample_superstore.csv`."
        " Use the sidebar filters to refine results, and open any page from the Streamlit pages menu."
    )

if st.button("Reload data"):
    st.experimental_rerun()

st.header("Executive Summary")

try:
    df = load_superstore_data()
    metrics = calc_kpis(df)
    display_metrics(df, metrics)
    st.subheader("Key snapshot")
    summary = top_bottom_summary(df)
    st.write(summary)
except FileNotFoundError:
    st.error("sample_superstore.csv not found in superstore_dashboard/data/. Add your dataset and refresh.")
