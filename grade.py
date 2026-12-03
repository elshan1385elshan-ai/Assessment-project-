
import streamlit as st
import pandas as pd
import logging

from pathlib import Path

# خاموش کردن لاگ‌های بی‌خطر ویندوز
logging.getLogger("asyncio").setLevel(logging.CRITICAL)

from sklearn.preprocessing import (
    StandardScaler,
    OneHotEncoder
)

from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline

from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import (
    KFold,
    GridSearchCV,
    cross_val_score
)


# تنظیمات صفحه
st.set_page_config(
    page_title="تخمین رتبه",
    page_icon="📊",
    layout="centered"
)


# خواندن فایل CSV
data_path = Path(__file__).resolve().parent / "experimental.csv"
data = pd.read_csv(data_path)


# تنظیمات ظاهری
st.markdown("""
<style>
html, body, [class*="st-"] {
    direction: rtl;
    text-align: right;
}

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


# عنوان صفحه
st.title("محل ارزشیابی")

with st.container(border=True):

    st.subheader("نمره هایتان را در اینجا وارد نمایید.")

    selection_field = st.selectbox(
        "انتخاب رشته",
        ["انسانی", "ریاضی", "تجربی"]
    )

    study_hours = st.number_input(
        "ساعت مطالعه روزانه",
        max_value=14,
        min_value=0,
        value=10
    )

    study_days = st.number_input(
        "روز های مطالعه هفتگی",
        max_value=6,
        min_value=0,
        value=5
    )


    # مقدار پیش‌فرض صفر برای همه درس‌ها
    math_tests = 0
    physics_tests = 0
    chemistry_tests = 0
    biology_tests = 0
    geology_tests = 0

    literature_tests = 0
    arabic_tests = 0
    philosophy_tests = 0
    sociology_tests = 0
    economics_tests = 0


    # رشته تجربی
    if selection_field == "تجربی":

        math_tests = st.number_input(
            "از ریاضی چند تا تست زدی؟",
            max_value=300,
            min_value=0,
            value=100
        )

        physics_tests = st.number_input(
            "از فیزیک چند تا تست زدی؟",
            max_value=300,
            min_value=0,
            value=100
        )

        chemistry_tests = st.number_input(
            "از شیمی چند تا تست زدی؟",
            max_value=500,
            min_value=0,
            value=250
        )

        biology_tests = st.number_input(
            "از زیست چند تا تست زدی؟",
            max_value=500,
            min_value=0,
            value=250
        )


    # رشته انسانی
    elif selection_field == "انسانی":

        literature_tests = st.number_input(
            "از ادبیات چند تا تست زدی؟",
            max_value=250,
            min_value=0,
            value=100
        )

        arabic_tests = st.number_input(
            "از عربی چند تا تست زدی؟",
            max_value=250,
            min_value=0,
            value=100
        )

        philosophy_tests = st.number_input(
            "از فلسفه چند تا تست زدی؟",
            max_value=300,
            min_value=0,
            value=100
        )

        sociology_tests = st.number_input(
            "از جامعه شناسی چند تا تست زدی؟",
            max_value=300,
            min_value=0,
            value=100
        )

        economics_tests = st.number_input(
            "از اقتصاد چند تا تست زدی؟",
            max_value=200,
            min_value=0,
            value=50
        )


    # رشته ریاضی
    elif selection_field == "ریاضی":

        math_tests = st.number_input(
            "از ریاضی چند تا تست زدی؟",
            max_value=300,
            min_value=0,
            value=100
        )

        physics_tests = st.number_input(
            "از فیزیک چند تا تست زدی؟",
            max_value=300,
            min_value=0,
            value=100
        )

        chemistry_tests = st.number_input(
            "از شیمی چند تا تست زدی؟",
            max_value=300,
            min_value=0,
            value=100
        )


    # دکمه تخمین رتبه
    if st.button("تخمین رتبه با وضعیت مطالعه خود"):

        @st.cache_resource(show_spinner="در حال آموزش مدل (فقط بار اول)...")
        def model_data(df):
            # دادهها را بهعنوان آرگومان میگیریم تا با تغییر experimental.csv
            # کش هم بهصورت خودکار باطل شود و مدل قدیمی نمایش داده نشود.
            x = df[
                [
                    "field",
                    "study_hours",
                    "study_days",
                    "math_tests",
                    "physics_tests",
                    "chemistry_tests",
                    "biology_tests",
                    "literature_tests",
                    "arabic_tests",
                    "philosophy_tests",
                    "sociology_tests",
                    "economics_tests"
                ]
            ]

            y = df["rank"]

            numerical_feature = [
                "study_hours",
                "study_days",
                "math_tests",
                "physics_tests",
                "chemistry_tests",
                "biology_tests",
                "literature_tests",
                "arabic_tests",
                "philosophy_tests",
                "sociology_tests",
                "economics_tests"
            ]

            categorical_feature = ["field"]

            preproc = ColumnTransformer(
                transformers=[
                    (
                        "num",
                        StandardScaler(),
                        numerical_feature
                    ),
                    (
                        "cat",
                        OneHotEncoder(handle_unknown="ignore"),
                        categorical_feature
                    )
                ]
            )

            model_forest = Pipeline([
                ("preprocessor", preproc),

                ("regression", RandomForestRegressor(
                    n_estimators=300,
                    max_depth=10,
                    min_samples_split=2,
                    min_samples_leaf=1,
                    max_features=1.0,
                    random_state=40,
                    n_jobs=-1
                )),
            ])

            k_fold = KFold(
                n_splits=5,
                shuffle=True,
                random_state=40
            )

            param_grid = {
                "regression__n_estimators": [100, 150, 50],
                "regression__max_depth": [20, 10, 30, None],
                "regression__min_samples_split": [2, 5, 1],
                "regression__min_samples_leaf": [1, 2],
                "regression__max_features": [1.0]
            }

            grid_search = GridSearchCV(
                estimator=model_forest,
                param_grid=param_grid,
                cv=k_fold,
                scoring="neg_mean_absolute_error",
                n_jobs=-1
            )

            grid_search.fit(x, y)

            return grid_search


        # نگاشت نام فارسی رشته به نام انگلیسی موجود در فایل داده
        field_map = {
            "تجربی": "empirical",
            "انسانی": "humanic",
            "ریاضی": "math"
        }


        new_data = pd.DataFrame([{
            "field": field_map.get(selection_field, selection_field),
            "study_hours": study_hours,
            "study_days": study_days,
            "math_tests": math_tests,
            "physics_tests": physics_tests,
            "chemistry_tests": chemistry_tests,
            "biology_tests": biology_tests,
            "literature_tests": literature_tests,
            "arabic_tests": arabic_tests,
            "philosophy_tests": philosophy_tests,
            "sociology_tests": sociology_tests,
            "economics_tests": economics_tests
        }])


        model = model_data(data)

        # رتبه پیش‌بینی‌شده
        predicted_rank = model.best_estimator_.predict(new_data)[0]

        st.divider()

        st.subheader("نتیجه تخمین شما")

        # خطای مدل
        cv_mae = -model.best_score_
        low = max(1, predicted_rank - cv_mae)
        high = predicted_rank + cv_mae

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric("رتبه تخمینی", f"{predicted_rank:,.0f}")

        with col2:
            st.metric("خطای میانگین (MAE)", f"{cv_mae:,.2f}")

        with col3:
            st.metric("بازه تخمین", f"{low:,.0f} – {high:,.0f}")

        st.caption(
            f"با توجه به خطای مدل، رتبه واقعی شما احتمالاً بین "
            f"{low:,.2f} و {high:,.2f} است."
        )

        # خلاصه ورودیها
        with st.container(border=True):
            st.markdown("### خلاصه اطلاعات ورودی")
            total_tests = (
                math_tests + physics_tests + chemistry_tests + biology_tests
                + literature_tests + arabic_tests + philosophy_tests
                + sociology_tests + economics_tests
            )
            summary = pd.DataFrame(
                {
                    "مقدار": [
                        selection_field,
                        f"{study_hours} ساعت",
                        f"{study_days} روز در هفته",
                        f"{total_tests} تست",
                    ]
                },
                index=[
                    "رشته",
                    "ساعت مطالعه روزانه",
                    "روزهای مطالعه هفتگی",
                    "مجموع تستها",
                ],
            )
            st.table(summary)

        # نمودار توزیع تستها
        subject_stats = {
            "ریاضی": math_tests,
            "فیزیک": physics_tests,
            "شیمی": chemistry_tests,
            "زیست": biology_tests,
            "ادبیات": literature_tests,
            "عربی": arabic_tests,
            "فلسفه": philosophy_tests,
            "جامعهای": sociology_tests,
            "اقتصاد": economics_tests,
        }
        subject_stats = {k: v for k, v in subject_stats.items() if v > 0}
        if subject_stats:
            st.markdown("### توزیع تستهای زده شده")
            st.bar_chart(pd.Series(subject_stats, name="تعداد تست"))

        # تفسیر و پیشنهاد
        if cv_mae < 100:
            st.success(
                "خطای مدل دو رقمی است و تخمین از دقت قابل قبولی برخوردار است."
            )
        else:
            st.warning(
                f"خطای مدل {cv_mae:,.2f} رتبه است؛ تخمین را بااحتیاط در نظر بگیرید."
            )

        if study_hours < 6:
            st.info("پیشنهاد: ساعات مطالعه روزانه خودرا حداقل به ۶ ساعت برسانید.")
        elif study_days < 4:
            st.info("پیشنهاد: تعداد روزهای مطالعه هفتگی خودرا افزایش دهید.")
        else:
            st.info("پیشنهاد: تعداد تستهای دروس ضعیفتر را افزایش دهید.")

        # جزئیات مدل
        with st.expander("📈 جزئیات بیشتر مدل"):

            st.write("**پارامترهای بهینه‌ی یافت‌شده:**")

            st.json(model.best_params_)

            st.write(
                f"**بهترین امتیاز اعتبارسنجی متقاطع:** "
                f"{-model.best_score_:.4f} (MAE)"
            )

            cv_results = model.cv_results_

            st.write(
                f"**تعداد کل ترکیب‌های پارامتر:** "
                f"{len(cv_results['params'])}"
            )

            st.write(
                f"**رتبه‌ی بهترین مدل:** "
                f"{model.best_index_ + 1} "
                f"از {len(cv_results['params'])}"
            )

        # گزارش قابل دانلود
        report = (
            f"گزارش تخمین رتبه\n"
            f"================\n"
            f"رشته: {selection_field}\n"
            f"ساعت مطالعه روزانه: {study_hours}\n"
            f"روزهای مطالعه هفتگی: {study_days}\n"
            f"مجموع تستها: {total_tests}\n"
            f"رتبه تخمینی: {predicted_rank:,.0f}\n"
            f"بازه تخمین: {low:,.2f} تا {high:,.2f}\n"
            f"میانگین خطا (MAE): {cv_mae:,.2f}\n"
        )
        st.download_button(
            "📥 دانلود خلاصه نتایج",
            data=report.encode("utf-8"),
            file_name="self_assessment_report.txt",
            mime="text/plain",
        )

if st.button("🏠 بازگشت به صفحه اصلی"):
    st.switch_page("home.py")
