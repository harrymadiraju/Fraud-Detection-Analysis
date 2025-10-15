
import streamlit as st
st.title("Fraud Analysis Report")

with open("Fraud-Detection-Analysis.html", "r", encoding="utf -8") as f:
    html_content = f.read()

st.components.v1.html(html_content, height = 800, scrolling = True)