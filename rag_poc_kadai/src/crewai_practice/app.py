import streamlit as st
from dotenv import load_dotenv
load_dotenv()
from crewai_practice.runner import run_crew

st.set_page_config(page_title="我が家の献立エージェント", layout="centered")
st.title("我が家の献立エージェント")

if "messages" not in st.session_state:
   st.session_state["messages"] = []

# 既存履歴を描画
for m in st.session_state["messages"]:
   with st.chat_message(m["role"]):
       st.write(m["content"])

user_input = st.chat_input("質問を入力してください")

if user_input:
   # ユーザー発言を保存＆描画
   st.session_state["messages"].append({"role": "user", "content": user_input})
   with st.chat_message("user"):
       st.write(user_input)

   # CrewAI実行
   with st.chat_message("assistant"):
       with st.spinner("AIエージェントが調査・回答中..."):
           answer = run_crew(user_input)
       st.write(answer)

   # AI発言を保存
   st.session_state["messages"].append({"role": "assistant", "content": answer})