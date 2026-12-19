import streamlit as st
from groq import Groq

st.set_page_config(page_title="myapp_llm" , layout="centered") 

st.title("AI Interview Assistant")

st.caption("Launched by Bhoomika T")

st.caption("This application geneates Questions and answers for interviews")
elif page == "Profile":
    st.title("Welcome to My Profile! 👋")
    st.subheader("Hello, I'm Fiza!")

    st.write("""
    Welcome to my personal profile.

    I am a passionate and enthusiastic engineering student
    currently pursuing my B.E. in Artificial Intelligence
    and Machine Learning.

    I am interested in exploring Artificial Intelligence,
    Machine Learning, Generative AI and Agentic AI.
    I enjoy learning new technologies, building hands-on
    projects and improving my knowledge and skills.

    I believe in continuous learning and growing through
    practical experience.
    """)

    st.divider()

    st.subheader("🎓 Academic Details")
    st.write("**Name:BHOOMIKA T")
    st.write("**USN:1SV24AI006")
    st.write("**Department: Artificial Intelligence & Machine Learning")
    st.write("**College: Shridevi Institute of Engineering")
    st.write("**Year:** 3rd Year")
    st.write("**CGPA:9.05")

    st.divider()

    st.subheader("💡 Interests")
    st.write("""
    - Generative AI
    - Agentic AI
    - Deep Learning
    - Artificial Intelligence
    - Continuous Learning
    """)

    st.success("Thank you for visiting my profile! 😊")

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
  
  
