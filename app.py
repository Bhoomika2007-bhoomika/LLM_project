import streamlit as st
import groq as Groq

st.set_page_config(page_title="myapp_llm" , layout="centered") 

st.title("AI Interview Assistant")

st.caption("Launched by Bhoomika T")

st.caption("This application geneates Questions and answers for interviews")

role = st.selectbox("Job role",["Python Developer","ML Developer","Data Analyst","Software Engineer","Devops Engineer","Network Engineer"])

role=st.selectbox("difficulty",["Beginner","Intermediate","Advanced"])
