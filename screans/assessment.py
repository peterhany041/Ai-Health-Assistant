import streamlit as st

DISEASES = [
    ("Stroke", "🧠", "Assess stroke-related risk factors"),
    ("Diabetes", "🩸", "Review metabolic health indicators"),
    ("Heart Disease", "❤️", "Explore cardiovascular risk"),
    ("Kidney Disease", "◒", "Review kidney-health indicators"),
    ("Breast_Cancer Disease", "🎗️", "Assess tumour measurement patterns"),
]


def assessment_page():
    # إجبار التنسيقات وتوحيد ألوان الحقول والنصوص لتظهر بوضوح تام
    st.markdown(
        """
        <style>
        /* إجبار خلفية الصفحة لتكون فاتحة */
        .stApp {
            background-color: #F8FAFC !important;
        }

        /* إصلاح ألوان عناوين الحقول (Labels) لتكون داكنة وواضحة جداً */
        label, 
        label p, 
        div[data-testid="stWidgetLabel"] p,
        div[data-baseweb="field"] label {
            color: #0F172A !important;
            font-weight: 600 !important;
            font-size: 0.95rem !important;
        }

        /* إصلاح خلفية وألوان حقول الإدخال وقوائم الاختيار */
        div[data-baseweb="input"] > div, 
        div[data-baseweb="select"] > div {
            background-color: #FFFFFF !important;
            color: #0F172A !important;
            border: 1px solid #CBD5E1 !important;
            border-radius: 8px !important;
        }

        /* لون النص المدخل والأرقام داخل الحقول */
        input {
            color: #0F172A !important;
            -webkit-text-fill-color: #0F172A !important;
        }

        /* تحسين شكل بطاقة الـ BMI */
        div[data-testid="stMetricValue"] {
            color: #0F172A !important;
        }

        /* تنسيقات الهيدر والشارات */
        .page-head { padding: 8px 0 16px; }
        .page-head h1 { font-size: 2.2rem; margin: 0 0 6px 0; color: #0F172A; }
        .page-head p { color: #475569; margin: 0; font-size: 1rem; }
        
        .step-badge {
            display: inline-block;
            background: #E8F6F7;
            color: #07616B;
            padding: 4px 12px;
            border-radius: 999px;
            font-size: 0.78rem;
            font-weight: 700;
            margin-bottom: 12px;
        }
        
        .card-icon { font-size: 1.8rem; margin-bottom: 8px; }
        .card-desc { color: #627D98; font-size: 0.88rem; min-height: 42px; margin-bottom: 12px; }
        </style>
        """,
        unsafe_allow_html=True,
    )

    # الهيدر والبادج الأول
    st.markdown(
        """
        <div class="page-head">
            <div class="step-badge">STEP 1 OF 2 · YOUR HEALTH PROFILE</div>
            <h1>Start your health assessment</h1>
            <p>Complete a short general profile, then select the assessment you would like to run.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    if st.button("← Back to overview", type="secondary"):
        st.session_state.page = "home"
        st.rerun()

    # نموذج البيانات العامة
    with st.container(border=True):
        st.subheader("General health information")
        st.caption("This profile is reused in the selected assessment.")

        col1, col2, col3 = st.columns(3)
        with col1:
            age = st.number_input("Age", min_value=1, max_value=120, value=30)
            gender = st.selectbox("Gender", ["Male", "Female"])
        with col2:
            height = st.number_input(
                "Height (cm)", min_value=100, max_value=250, value=170
            )
            weight = st.number_input(
                "Weight (kg)", min_value=20, max_value=250, value=70
            )
        with col3:
            smoking_status = st.selectbox(
                "Smoking status",
                ["never smoked", "formerly smoked", "smokes", "Unknown"],
            )
            physical_activity = st.selectbox(
                "Physical activity", ["Low", "Medium", "High"]
            )

        family_history = st.selectbox(
            "Family history of chronic disease",
            ["No", "Yes"],
            help="A close family member with a relevant long-term condition.",
        )

    # حساب الـ BMI
    bmi = weight / ((height / 100) ** 2)
    bmi_col, guidance_col = st.columns([1, 2])
    with bmi_col:
        st.metric("Calculated BMI", f"{bmi:.1f}")
    with guidance_col:
        st.info(
            "Your BMI is calculated from the height and weight entered above and is used only as one of several screening indicators."
        )

    st.session_state.general_data = {
        "age": age,
        "gender": gender,
        "bmi": bmi,
        "smoking_status": smoking_status,
        "physical_activity": physical_activity,
        "family_history": family_history,
    }

    # الخطوة الثانية: اختيار النموذج
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown(
        '<div class="step-badge">STEP 2 OF 2 · CHOOSE A MODEL</div>',
        unsafe_allow_html=True,
    )
    st.subheader("What would you like to assess?")
    st.caption("Select one assessment to continue to its detailed health questions.")

    # عرض الخيارات في كروت أنيقة
    cols = st.columns(3)
    for index, (name, icon, description) in enumerate(DISEASES):
        with cols[index % 3]:
            with st.container(border=True):
                st.markdown(
                    f"""
                    <div class="card-icon">{icon}</div>
                    <strong>{name.replace("_", " ")}</strong>
                    <div class="card-desc">{description}</div>
                    """,
                    unsafe_allow_html=True,
                )
                if st.button(
                    "Continue", key=f"choose_{name}", use_container_width=True
                ):
                    st.session_state.selected_disease = name
                    st.session_state.page = "disease"
                    st.rerun()
