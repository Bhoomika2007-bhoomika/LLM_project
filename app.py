import streamlit as st
from groq import Groq

st.set_page_config(page_title="myapp_llm" , layout="centered") 

st.title("AI Interview Assistant")

st.caption("Launched by Bhoomika T")

st.caption("This application geneates Questions and answers for interviews")
with st.sidebar:
    st.title("Menu")

    page = st.radio("Navigation", ["Page Info", "Profile"])

    if page == "Page Info":
        st.subheader("About the Application")
        st.write("""
        AI Interview Assistant generates interview
        questions and answers based on the selected
        job role and difficulty level.
        """)

    elif page == "Profile":
        st.title("Welcome to My Profile! 👋")
        st.subheader("Hello, I'm Bhoomika T!")

        st.write("""
        I am a passionate engineering student pursuing
        B.E. in Artificial Intelligence and Machine Learning.

        I am interested in Generative AI, Agentic AI,
        Deep Learning and Machine Learning.
        """)

        st.divider()

        st.subheader("🎓 Academic Details")
        st.write("Name: Bhoomika T")
        st.write("USN: 1SV24AI006")
        st.write("Department: AI & ML")
        st.write("College: Shridevi Institute of Engineering")
        st.write("Year: 3rd Year")
        st.write("CGPA: 9.05")
        st.write("Hobbies:Travelling,Cooking and listening to music")

        st.divider()

        st.subheader("💡 Interests")
        st.write("Generative AI, Agentic AI, Deep Learning")

      
    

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
  
  
