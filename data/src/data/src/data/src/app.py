import streamlit as st
from data_loader import load_data
from metrics import discount_rate

st.title("REIT分析ツール")

df = load_data()

df["NAVディスカウント率"] = df.apply(
    lambda x: discount_rate(x["price"], x["nav"]),
    axis=1
)

st.dataframe(df)

st.bar_chart(df.set_index("name")["distribution_yield"])
