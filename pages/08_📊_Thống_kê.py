import streamlit as st

from database import Database

db = Database()

st.set_page_config(
    page_title="Thống kê",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Thống kê hệ thống")

st.markdown("---")

count = db.get_count()

history = db.get_all()

col1, col2 = st.columns(2)

with col1:

    st.metric(
        label="📝 Tổng số hội thoại",
        value=count
    )

with col2:

    if count > 0:
        latest = history[0][3]
    else:
        latest = "Chưa có"

    st.metric(
        label="🕒 Hội thoại gần nhất",
        value=latest
    )

st.markdown("---")

if count == 0:

    st.info("Hiện chưa có dữ liệu để thống kê.")

else:

    st.success(f"Hệ thống đã lưu {count} hội thoại.")

    st.progress(min(count / 100, 1.0))

st.markdown("---")

st.subheader("📌 Thông tin hệ thống")

st.write("🤖 AI Model: Llama 3.2")

st.write("🌐 Framework: Streamlit")

st.write("🗄 Database: SQLite")

st.write("💻 Ngôn ngữ: Python")

st.markdown("---")

st.info("Dữ liệu thống kê được lấy từ cơ sở dữ liệu SQLite.")