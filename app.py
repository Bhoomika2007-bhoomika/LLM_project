import streamlit as st
from groq import Groq

st.set_page_config(page_title="myapp_llm" , layout="centered") 

st.title("AI Interview Assistant")

st.caption("Launched by Bhoomika T")

st.caption("This application geneates Questions and answers for interviews")
page = st.sidebar.radio("Menu", ["Page Information", "Profile Information"])

if page == "Page Information":
    st.sidebar.write("Welcome to AI Interview Assistant!")
    st.sidebar.write("This application helps students and job seekers prepare for technical interviews.")
    st.sidebar.write("Features:")
    st.sidebar.write("• Generate interview questions and answers.")
    st.sidebar.write("• Choose different job roles.")
    st.sidebar.write("• Select Beginner, Intermediate or Advanced difficulty.")
    st.sidebar.write("• Generate 1 to 10 questions.")
    st.sidebar.write("• Uses Groq AI models for generating responses.")
    st.sidebar.write("Goal: Improve interview preparation and technical knowledge.")

else:
    st.sidebar.write("Name: Bhoomika T")
    st.sidebar.write("Role: Python Developer")
    st.sidebar.write("Project: AI Interview Assistant")
    st.sidebar.write("Technology: Python, Streamlit, Groq API")


role = st.selectbox("Job role",["Python developer","ML Developer","Data Analyst","Software Engineer","Devops Engineer","Network Engineer"])

difficulty=st.selectbox("Difficulty",["Beginner","Intermediate","Advanced"])

mymodel=st.selectbox("Model",["qwen/qwen3.8-27b","openai/gpt-oss-20b","openai/gpt-oss-120b"])

number = st.slider("Number of Questions", 1, 10, 5)

key=st.secrets['GROQ_API_KEY']

prompt="Give " + str(number) + "  Frequently asked Interview Questions with Answers for the job role "+ role + " with " + difficulty + "difficulty level"

client = Groq(api_key=key)

if st.button("Generate"):
  response=client.chat.completions.create(
    model = mymodel,
    messages = [
      { 
        "role":"system",
        "content":"you are an expert and experienced Technical Interviewer"
      },
      {
        "role":"user",
        "content":prompt
      }],
    temperature=0.3
  )
  st.write(response.choices[0].message.content)

st.caption("Powered by GitHub and Streamlit")
  
  
