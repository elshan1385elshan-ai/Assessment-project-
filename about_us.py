
import streamlit as st

st.set_page_config(
    page_title="درباره ما",
    page_icon="ℹ️",
    layout="centered"
)

st.markdown("""
<style>
html, body, [class*="st-"] {
    direction: rtl;
    text-align: right;
}

.stApp {
    background: linear-gradient(to right, #FF4500, #FFA500);
}
</style>
""", unsafe_allow_html=True)


st.title("درباره ما")

with st.container(border=True):

 st.markdown("""
 <div style="
   background: #00008B;
   padding: 50px 40px;
   border-radius: 18px;
   margin-bottom: 10px;
 ">

  <h3 style="
    color: white;
    font-size: 20px;
    margin-bottom: 14px;
  ">
   درباره ما 
  </h3>

  <p style="color: white; font-size: 14px; margin-bottom: 10px;">
   سازنده این برنامه: الشن عظیم زاده
  </p>

  <p style="color: white; font-size: 14px; margin-bottom: 10px;">
    این برنامه به کمک یادگیری ماشین ساخته شده است.
    در صورت وجود مشکل می‌توانید با ما در تماس باشید.
  </p>

  <p style="color: white; font-size: 14px; margin-bottom: 10px;">
    شماره تلفن : 0992 631 6385
  </p>

 </div>
 """,unsafe_allow_html=True)

if st.button("🏠 بازگشت به صفحه اصلی"):
    st.switch_page("home.py")
