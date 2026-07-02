import streamlit as st

from gpt_service import ask_ai
from database import Database

db = Database()

st.set_page_config(
    page_title="Dịch văn bản",
    page_icon="🌍",
    layout="wide"
)

st.title("🌍 Dịch văn bản")

st.markdown("### Dịch văn bản bằng AI")

st.markdown("---")

text = st.text_area(
    "Nhập văn bản cần dịch",
    height=250,
    placeholder="Ví dụ: Hello everyone, how are you today?"
)

language = st.selectbox(
    "Chọn ngôn ngữ",
    [
        "Tiếng Anh",
        "Tiếng Việt",
        "Tiếng Nhật",
        "Tiếng Hàn",
        "Tiếng Trung"
    ]
)

st.markdown("")

if st.button("🌍 Dịch", use_container_width=True):

    if not text.strip():

        st.warning("⚠️ Vui lòng nhập văn bản cần dịch.")

    else:

        prompt = f"""
Bạn là một dịch giả chuyên nghiệp.

Hãy dịch đoạn văn sau sang {language}.

Chỉ trả về nội dung đã dịch, không giải thích thêm.

Văn bản:

{text}
"""

        with st.spinner("🤖 AI đang dịch..."):

            answer = ask_ai(prompt)

        db.save(
            f"Dịch sang {language}: {text}",
            answer
        )

        st.markdown("---")

        st.subheader("📄 Kết quả")

        st.write(answer)

        st.success("✅ Đã lưu vào lịch sử.")