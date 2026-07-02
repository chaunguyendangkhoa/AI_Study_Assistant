import streamlit as st

from gpt_service import ask_ai
from database import Database

db = Database()

st.set_page_config(
    page_title="Hỗ trợ lập trình",
    page_icon="💻",
    layout="wide"
)

st.title("💻 Hỗ trợ lập trình")

st.markdown("### AI hỗ trợ viết và giải thích mã nguồn")

st.markdown("---")

language = st.selectbox(
    "Ngôn ngữ lập trình",
    [
        "Python",
        "C++",
        "Java",
        "C#",
        "SQL",
        "HTML",
        "CSS",
        "JavaScript"
    ]
)

request = st.text_area(
    "Nhập yêu cầu",
    height=250,
    placeholder="Ví dụ: Viết chương trình quản lý sinh viên bằng Python sử dụng hướng đối tượng."
)

st.markdown("")

if st.button("💻 Sinh mã nguồn", use_container_width=True):

    if not request.strip():

        st.warning("⚠️ Vui lòng nhập yêu cầu.")

    else:

        prompt = f"""
Bạn là lập trình viên cao cấp.

Hãy viết chương trình bằng {language}.

Yêu cầu:

{request}

Quy định:

- Viết code đầy đủ.
- Code rõ ràng, dễ đọc.
- Có chú thích.
- Giải thích từng phần của chương trình.
- Nếu có nhiều cách thì chọn cách tối ưu.
"""

        with st.spinner("🤖 AI đang sinh mã nguồn..."):

            answer = ask_ai(prompt)

        db.save(
            f"Lập trình ({language}): {request}",
            answer
        )

        st.markdown("---")

        st.subheader("📝 Yêu cầu")

        st.info(request)

        st.subheader("💻 Kết quả")

        st.code(answer)

        st.success("✅ Đã lưu vào lịch sử.")