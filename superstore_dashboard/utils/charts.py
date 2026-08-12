import streamlit as st
import pandas as pd
import plotly.express as px


def line_chart(df: pd.DataFrame, date_col: str, value_col: str, title: str, freq: str = "M"):
    data = df.groupby(pd.Grouper(key=date_col, freq=freq))[value_col].sum().reset_index()
    fig = px.line(data, x=date_col, y=value_col, title=title, markers=True)
    return fig


def bar_chart(df: pd.DataFrame, group_col: str, value_col: str | None, title: str, top_n: int = None, aggfunc: str = "sum"):
    if value_col is None:
        data = df.groupby(group_col).size().reset_index(name="value")
    elif aggfunc == "sum":
        data = df.groupby(group_col)[value_col].sum().reset_index(name=value_col)
    elif aggfunc == "count":
        data = df.groupby(group_col)[value_col].count().reset_index(name=value_col)
    elif aggfunc == "nunique":
        data = df.groupby(group_col)[value_col].nunique().reset_index(name=value_col)
    else:
        data = df.groupby(group_col)[value_col].sum().reset_index(name=value_col)

    sort_col = "value" if value_col is None else value_col
    data = data.sort_values(sort_col, ascending=False)
    if top_n:
        data = data.head(top_n)
    fig = px.bar(data, x=group_col, y=sort_col, title=title, text=sort_col)
    return fig


def scatter_chart(df: pd.DataFrame, x_col: str, y_col: str, color_col: str | None, title: str):
    fig = px.scatter(df, x=x_col, y=y_col, color=color_col, title=title, hover_data=df.columns)
    return fig


def histogram(df: pd.DataFrame, column: str, title: str):
    fig = px.histogram(df, x=column, nbins=30, title=title)
    return fig
