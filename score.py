import streamlit as st

# نقطه ورود برنامه (همان فایلی که با «streamlit run score.py» اجرا میشود).
# محتوای صفحه اصلی در home.py قرار دارد تا این فایل فقط مسیریابی را انجام دهد.
# اگر فایل ورودی خودش یکی از صفحات باشد، هنگام اجرای صفحه دوباره خودش را
# اجرا میکند و به RecursionError منجر میشود.

home = st.Page("home.py", title="خود دانی", icon="🏠", default=True)
grade = st.Page("grade.py", title="خود دانی / تخمین رتبه", icon="📝")
about = st.Page("about_us.py", title="خود دانی / درباره ما", icon="ℹ️")

pg = st.navigation([home, grade, about], position="hidden")
pg.run()