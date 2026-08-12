import streamlit as st
import pandas as pd
import plotly.express as px


def line_chart(df: pd.DataFrame, date_col: str, value_col: str, title: str):
    data = df.groupby(pd.Grouper(key=date_col, freq="M"))[value_col].sum().reset_index()
    fig = px.line(data, x=date_col, y=value_col, title=title, markers=True)
    st.plotly_chart(fig, use_container_width=True)


def bar_chart(df: pd.DataFrame, group_col: str, value_col: str, title: str, top_n: int = None):
    data = df.groupby(group_col)[value_col].sum().reset_index().sort_values(value_col, ascending=False)
    if top_n:
        data = data.head(top_n)
    fig = px.bar(data, x=group_col, y=value_col, title=title, text=value_col)
    st.plotly_chart(fig, use_container_width=True)


def scatter_chart(df: pd.DataFrame, x_col: str, y_col: str, color_col: str | None, title: str):
    fig = px.scatter(df, x=x_col, y=y_col, color=color_col, title=title, hover_data=df.columns)
    st.plotly_chart(fig, use_container_width=True)


def histogram(df: pd.DataFrame, column: str, title: str):
    fig = px.histogram(df, x=column, nbins=30, title=title)
    st.plotly_chart(fig, use_container_width=True)
