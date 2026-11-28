
import streamlit as st

st.set_page_config(
    page_title="خود دانی",
    page_icon="🎓",
    layout="centered"
)

# تنظیمات راست‌چین
st.markdown("""
<style>
html, body, [class*="st-"] {
    direction: rtl;
    text-align: right;
}
</style>
""", unsafe_allow_html=True)

# طراحی پس‌زمینه و دکمه‌ها
st.markdown("""
<style>
.stApp {
  background: linear-gradient(to right, #FF4500, #FFA500);
}

.stButton > button {
  background: linear-gradient(135deg, #800000, #00008B);
  color: #FFFFE0;
  border: none;
  border-radius: 14px;
  padding: 10px 24px;
  font-weight: bold;
  font-size: 16px;
  box-shadow: 0 4px 10px rgba(0, 0, 0, 0.3);
  transition: transform 0.2s ease, box-shadow 0.2s ease;
}

.stButton > button:hover {
  transform: translateY(-2px);
  box-shadow: 0 6px 14px rgba(0, 0, 0, 0.4);
  color: white;
}

.stButton > button:active {
  transform: translateY(0);
  box-shadow: 0 2px 6px rgba(0, 0, 0, 0.3);
}
</style>
""", unsafe_allow_html=True)


# عنوان اصلی برنامه
st.markdown("""
<div style="
  background: #800000;
  padding: 50px 40px;
  border-radius: 18px;
  margin-bottom: 10px;
">
  <h1 style="
    color: #FFFFE0;
    font-size: 20px;
    margin-bottom: 14px;
  ">
    خود دانی
  </h1>

  <p style="color: white; font-size: 14px; margin-bottom: 10px;">
    این برنامه جهت پیش‌بینی وضعیت شما با استفاده از
    داده‌هایی که در خودش دارد طراحی شده است.
  </p>
</div>
""", unsafe_allow_html=True)

st.divider()


# بخش راهنمایی
with st.container(border=True):

  st.markdown("""
    <div style="
      background: #0000FF;
      padding: 50px 40px;
      border-radius: 18px;
      margin-bottom: 10px;
    ">

      <h3 style="
        color: white;
        font-size: 20px;
        margin-bottom: 14px;
      ">
        راهنمایی
      </h3>

      <p style="color: white; font-size: 12px; margin-bottom: 10px;">
       وارد صفحه تخمین خود شوید و خودتان را ارزیابی کنید!
      </p>

      <p style="color: white; font-size: 12px; margin-bottom: 10px;">
       ابتدا ساعت مطالعه روزانه و روزهای مطالعه هفتگی خود را وارد کنید.
      </p>

      <p style="color: white; font-size: 12px; margin-bottom: 10px;">
       سپس تعداد تست‌های دروس را وارد نمایید و در آخر
       دکمه تخمین رتبه با وضعیت مطالعه خود را کلیک کنید.
      </p>

    </div>
    """, unsafe_allow_html=True)

st.divider()

col1, col2 = st.columns(2)

with col1:
    if st.button("🎯 تخمین رتبه", width="stretch"):
        st.switch_page("grade.py")

with col2:
    if st.button("ℹ️ درباره ما", width="stretch"):
        st.switch_page("about_us.py")

st.divider()

st.info("برای ورود به بخش‌های مختلف برنامه از دکمه‌های بالا استفاده کنید.")
