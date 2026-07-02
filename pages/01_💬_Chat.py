import streamlit as st

from gpt_service import ask_ai
from database import Database

db = Database()

st.title("💬 Chat AI")

question = st.text_area(
    "Nhập câu hỏi",
    height=200,
    placeholder="Ví dụ: SQL JOIN là gì?"
)

if st.button("🚀 Gửi", use_container_width=True):

    if not question.strip():

        st.warning("Bạn chưa nhập câu hỏi.")

    else:

        with st.spinner("🤖 AI đang suy nghĩ..."):

            answer = ask_ai(question)

        st.markdown("---")

        st.subheader("❓ Câu hỏi")

        st.write(question)

        st.subheader("🤖 AI trả lời")

        st.write(answer)

        db.save(question, answer)

        st.success("Đã lưu vào lịch sử.")