import streamlit as st
import os
from dotenv import load_dotenv
load_dotenv()
from groq import groq

client=O(api_key=os.getenv("OPENAI_API_KEY"))

st.title("Hi! I am vaishu")
st.write("Your AI-Powerd ChatBot")

if "messages" not in st.session_state:
    st.session_state.messages=[]

for message in st.session_state.messages:
    with st.chat_message(
        message["role"]):
        st.write(message["content"])
    
user_input=st.chat_input("Ask Something...")

if user_input:
    st.session_state.messages.append({
        "role":"user",
        "content":user_input
    })
    with st.chat_message("user"):
        st.write(user_input)
    with st.chat_message("assistant"):
        with st.spinner("vaishu is thinking..."):
            try:
                response=client.chat.completions.create(
                   model="gpt-4o-mini",
                   messages=[
                       {
                           "role":"system",
                           "content":"You are a python tutor. Answer python related questions only"
                       }
                   ]+st.session_state.messages,
                   temperature=0.7
                )
                answer=response.choices[0].message.content
                st.write(answer)
                st.session_state.messages.append({
                    "role":"assistant",
                    "content":answer
                })
            except Exception as e:
                st.error(f"Error:{e}")