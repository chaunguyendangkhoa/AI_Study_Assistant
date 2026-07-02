import streamlit as st

from gpt_service import ask_ai
from database import Database

db = Database()

st.set_page_config(
    page_title="Tóm tắt văn bản",
    page_icon="📄",
    layout="wide"
)

st.title("📄 Tóm tắt văn bản")

st.markdown("### AI hỗ trợ tóm tắt văn bản dài")

st.markdown("---")

text = st.text_area(
    "Nhập văn bản cần tóm tắt",
    height=300,
    placeholder="Dán nội dung cần tóm tắt vào đây..."
)

summary_type = st.selectbox(
    "Kiểu tóm tắt",
    [
        "Ngắn gọn",
        "Chi tiết",
        "Gạch đầu dòng"
    ]
)

st.markdown("")

if st.button("📄 Tóm tắt", use_container_width=True):

    if not text.strip():

        st.warning("⚠️ Vui lòng nhập văn bản.")

    else:

        if summary_type == "Ngắn gọn":

            prompt = f"""
Hãy tóm tắt đoạn văn sau thật ngắn gọn.

{text}
"""

        elif summary_type == "Chi tiết":

            prompt = f"""
Hãy tóm tắt đoạn văn sau một cách đầy đủ và chi tiết.

{text}
"""

        else:

            prompt = f"""
Hãy tóm tắt đoạn văn sau dưới dạng các gạch đầu dòng.

{text}
"""

        with st.spinner("🤖 AI đang tóm tắt..."):

            answer = ask_ai(prompt)

        db.save(
            f"Tóm tắt ({summary_type}): {text}",
            answer
        )

        st.markdown("---")

        st.subheader("📄 Kết quả")

        st.write(answer)

        st.success("✅ Đã lưu vào lịch sử.")