import streamlit as st
from model_loader import load_model_bundle
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(
    page_title="Hospital Readmission Prediction",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------------------------------------------------------------------
# Healthcare AI Light Theme — Two-Color Clinical Palette with White
#   Color 1 (Clinical Teal):   #0D5C63  (Soft Tint: #EAF4F4)
#   Color 2 (Warm Coral):      #D95D39  (Soft Tint: #FDF1ED)
#   Main Background:           #F7FAFA
#   Card Background:           #FFFFFF
#   Main Text:                 #1B3438
#   Secondary Text:            #5A7175
#   Borders:                   #D3E3E4
# ---------------------------------------------------------------------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
    color: #1B3438;
}

/* Force clean light theme surfaces */
.stApp,
[data-testid="stAppViewContainer"],
[data-testid="stMain"] {
    background-color: #F7FAFA;
    color: #1B3438;
}

[data-testid="stHeader"] {
    background-color: #FFFFFF !important;
    border-bottom: 1px solid #D3E3E4;
    box-shadow: 0 1px 6px rgba(13, 92, 99, 0.04);
}

[data-testid="stHeader"]::before {
    content: "🏥  Hospital Readmission AI  •  30-Day Clinical Prediction";
    position: absolute;
    left: 3.5rem;
    top: 50%;
    transform: translateY(-50%);
    color: #0D5C63;
    font-weight: 700;
    font-size: 0.92rem;
    letter-spacing: -0.01em;
    pointer-events: none;
    white-space: nowrap;
}

.block-container {
    padding-top: 4.8rem !important;
    padding-bottom: 3.5rem;
    max-width: 1220px;
}

/* Typography */
.main h1 {
    color: #0D5C63;
    font-weight: 800;
    letter-spacing: -0.02em;
}

.main h2 {
    color: #0D5C63;
    font-weight: 700;
    letter-spacing: -0.01em;
}

.main h3 {
    color: #D95D39;
    font-weight: 700;
}

.main p, .main li {
    color: #1B3438;
    line-height: 1.6;
}

.main hr {
    margin-top: 1.75rem;
    margin-bottom: 1.75rem;
    border-color: #D3E3E4;
}

/* Light Sidebar */
[data-testid="stSidebar"] {
    background-color: #FFFFFF;
    border-right: 1px solid #D3E3E4;
}

[data-testid="stSidebarHeader"] {
    padding: 0.45rem 0.85rem 0.15rem 0.85rem !important;
    min-height: 0 !important;
    height: auto !important;
    margin-bottom: 0 !important;
}

[data-testid="stSidebar"] > div:first-child,
[data-testid="stSidebarUserContent"] {
    padding-top: 0.2rem !important;
    padding-left: 1rem !important;
    padding-right: 1rem !important;
    padding-bottom: 0.75rem !important;
}

.sidebar-brand {
    background: linear-gradient(145deg, #FFFFFF 0%, #EAF4F4 100%);
    border: 1px solid #D3E3E4;
    border-radius: 14px;
    padding: 0.85rem 1rem;
    margin-top: 0 !important;
    margin-bottom: 1.1rem;
    box-shadow: 0 2px 8px rgba(13, 92, 99, 0.05);
    display: flex;
    align-items: center;
    gap: 0.75rem;
}

.sidebar-logo-badge {
    width: 38px;
    height: 38px;
    min-width: 38px;
    border-radius: 10px;
    background: linear-gradient(135deg, #0D5C63 0%, #D95D39 100%);
    color: #FFFFFF;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 1.15rem;
    box-shadow: 0 2px 6px rgba(13, 92, 99, 0.16);
}

.nav-heading {
    color: #0D5C63;
    font-size: 1.05rem;
    font-weight: 800;
    letter-spacing: -0.015em;
    line-height: 1.2;
    margin-bottom: 0.12rem;
}

.nav-caption {
    color: #D95D39;
    font-size: 0.67rem;
    font-weight: 700;
    letter-spacing: 0.07em;
    text-transform: uppercase;
    line-height: 1.2;
}

/* Sidebar Navigation Radio Styling */
[data-testid="stSidebar"] [data-testid="stRadio"] > label {
    color: #5A7175 !important;
    font-size: 0.7rem !important;
    font-weight: 700 !important;
    letter-spacing: 0.09em;
    text-transform: uppercase;
    margin-bottom: 0.4rem !important;
    padding-left: 0.25rem;
}

[data-testid="stSidebar"] [role="radiogroup"] {
    display: flex !important;
    flex-direction: column !important;
    align-items: stretch !important;
    gap: 0.35rem !important;
    width: 100% !important;
}

[data-testid="stSidebar"] [role="radiogroup"] label {
    width: 100% !important;
    max-width: 100% !important;
    box-sizing: border-box !important;
    display: flex !important;
    align-items: center !important;
    background-color: #FFFFFF;
    border: 1px solid #E8F0F0;
    border-radius: 10px !important;
    padding: 0.58rem 0.85rem !important;
    margin: 0 !important;
    min-height: 0 !important;
    transition: all 0.15s ease;
    cursor: pointer;
}

[data-testid="stSidebar"] [role="radiogroup"] label:hover {
    background-color: #EAF4F4;
    border-color: #D3E3E4;
}

[data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) {
    background: linear-gradient(90deg, #0D5C63 0%, #0F6E76 100%);
    border: 1px solid #0D5C63;
    box-shadow: 0 3px 10px rgba(13, 92, 99, 0.18);
}

[data-testid="stSidebar"] [role="radiogroup"] label p {
    color: #1B3438 !important;
    font-weight: 600 !important;
    font-size: 0.91rem !important;
    line-height: 1.35 !important;
    margin: 0 !important;
}

[data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) p {
    color: #FFFFFF !important;
    font-weight: 700 !important;
}

.sidebar-footer {
    margin-top: 2.2rem;
    padding: 0.85rem 0.95rem;
    background-color: #FFFFFF;
    border: 1px solid #D3E3E4;
    border-radius: 12px;
    box-shadow: 0 2px 8px rgba(13, 92, 99, 0.04);
}

.sidebar-footer-badge {
    display: inline-block;
    background-color: #FDF1ED;
    color: #D95D39;
    border: 1px solid #F3D5CB;
    border-radius: 999px;
    padding: 0.18rem 0.6rem;
    font-size: 0.68rem;
    font-weight: 700;
    letter-spacing: 0.05em;
    text-transform: uppercase;
    margin-bottom: 0.6rem;
}

.sidebar-footer-row {
    display: flex;
    justify-content: space-between;
    align-items: center;
    font-size: 0.8rem;
    color: #5A7175;
    padding: 0.22rem 0;
    border-bottom: 1px dashed #E8F0F0;
}

.sidebar-footer-row:last-child {
    border-bottom: none;
}

.sidebar-footer-row strong {
    color: #0D5C63;
    font-weight: 700;
}

/* Bordered Card Containers */
[data-testid="stVerticalBlockBorderWrapper"] {
    background-color: #FFFFFF;
    border: 1px solid #D3E3E4 !important;
    border-radius: 14px !important;
    box-shadow: 0 2px 10px rgba(13, 92, 99, 0.05);
    padding: 1.2rem 1.35rem;
}

/* Metric Cards — Alternating Teal & Coral accents */
[data-testid="stMetric"] {
    background-color: #FFFFFF;
    padding: 1rem 1.15rem;
    border-radius: 12px;
    border: 1px solid #D3E3E4;
    border-left: 4px solid #0D5C63;
    box-shadow: 0 2px 8px rgba(13, 92, 99, 0.04);
}

[data-testid="column"]:nth-child(even) [data-testid="stMetric"] {
    border-left: 4px solid #D95D39;
}

[data-testid="stMetricLabel"] {
    color: #5A7175 !important;
    font-size: 0.84rem !important;
    font-weight: 600 !important;
}

[data-testid="stMetricValue"] {
    color: #0D5C63 !important;
    font-weight: 700 !important;
}

[data-testid="stMetricDelta"] {
    color: #D95D39 !important;
    font-weight: 700 !important;
}

/* Inputs & Labels */
.stSelectbox label,
.stNumberInput label {
    font-weight: 600 !important;
    color: #1B3438 !important;
    font-size: 0.88rem !important;
}

div[data-baseweb="select"] > div,
div[data-baseweb="input"] > div {
    background-color: #FFFFFF !important;
    border: 1px solid #D3E3E4 !important;
    border-radius: 8px !important;
    color: #1B3438 !important;
}

div[data-baseweb="select"] > div:focus-within,
div[data-baseweb="input"] > div:focus-within {
    border-color: #0D5C63 !important;
    box-shadow: 0 0 0 2px rgba(13, 92, 99, 0.14) !important;
}

/* Primary Action Button — Prominent Coral CTA with Teal Hover */
.stButton > button {
    background-color: #D95D39;
    color: #FFFFFF;
    border: 1px solid #D95D39;
    border-radius: 10px;
    padding: 0.75rem 1.4rem;
    font-weight: 700;
    font-size: 0.98rem;
    box-shadow: 0 4px 14px rgba(217, 93, 57, 0.25);
    transition: background-color 0.18s ease, border-color 0.18s ease, transform 0.12s ease;
}

.stButton > button:hover {
    background-color: #0D5C63;
    border-color: #0D5C63;
    color: #FFFFFF;
}

/* Progress bar in Coral */
[data-testid="stProgress"] > div > div > div > div {
    background-color: #D95D39 !important;
}

/* Expanders */
[data-testid="stExpander"] {
    background-color: #FFFFFF;
    border: 1px solid #D3E3E4 !important;
    border-radius: 12px !important;
    box-shadow: 0 1px 4px rgba(13, 92, 99, 0.03);
}

[data-testid="stExpander"] summary {
    color: #0D5C63 !important;
    font-weight: 600 !important;
}

/* Alerts & Dataframes */
[data-testid="stAlert"] {
    border-radius: 10px;
}

[data-testid="stDataFrame"] {
    border: 1px solid #D3E3E4;
    border-radius: 10px;
    overflow: hidden;
}

/* Reusable HTML Components */
.hero-card {
    background: linear-gradient(135deg, #FFFFFF 0%, #EAF4F4 62%, #FDF1ED 100%);
    border: 1px solid #D3E3E4;
    border-top: 5px solid #0D5C63;
    border-bottom: 3px solid #D95D39;
    border-radius: 16px;
    padding: 2.15rem 2.25rem;
    margin-bottom: 1.5rem;
    box-shadow: 0 6px 20px rgba(13, 92, 99, 0.07);
}

.hero-badge {
    display: inline-block;
    background-color: #D95D39;
    color: #FFFFFF;
    border-radius: 999px;
    padding: 0.3rem 0.9rem;
    font-size: 0.74rem;
    font-weight: 700;
    letter-spacing: 0.06em;
    text-transform: uppercase;
    margin-bottom: 0.85rem;
}

.hero-title {
    color: #0D5C63;
    font-size: 2.15rem;
    font-weight: 800;
    line-height: 1.2;
    margin: 0 0 0.65rem 0;
    letter-spacing: -0.02em;
}

.hero-subtitle {
    color: #1B3438;
    font-size: 1.06rem;
    font-weight: 500;
    line-height: 1.55;
    margin: 0;
    max-width: 780px;
}

.page-header {
    background: linear-gradient(90deg, #FFFFFF 0%, #FFFFFF 75%, #FDF1ED 100%);
    border: 1px solid #D3E3E4;
    border-left: 5px solid #0D5C63;
    border-right: 4px solid #D95D39;
    border-radius: 14px;
    padding: 1.35rem 1.6rem;
    margin-bottom: 1.5rem;
    box-shadow: 0 2px 10px rgba(13, 92, 99, 0.05);
}

.page-header-eyebrow {
    color: #D95D39;
    font-size: 0.76rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    margin-bottom: 0.3rem;
}

.page-header-title {
    color: #0D5C63;
    font-size: 1.7rem;
    font-weight: 800;
    margin: 0 0 0.3rem 0;
    letter-spacing: -0.015em;
}

.page-header-desc {
    color: #5A7175;
    font-size: 0.96rem;
    margin: 0;
}

.section-header-row {
    display: flex;
    align-items: center;
    gap: 0.75rem;
    margin-bottom: 0.35rem;
}

.section-badge-teal {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    background-color: #0D5C63;
    color: #FFFFFF;
    border-radius: 8px;
    font-size: 0.78rem;
    font-weight: 700;
    padding: 0.24rem 0.65rem;
}

.section-badge-coral {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    background-color: #D95D39;
    color: #FFFFFF;
    border-radius: 8px;
    font-size: 0.78rem;
    font-weight: 700;
    padding: 0.24rem 0.65rem;
}

.section-title {
    color: #0D5C63;
    font-size: 1.15rem;
    font-weight: 700;
    margin: 0;
}

.section-desc {
    color: #5A7175;
    font-size: 0.9rem;
    margin: 0 0 1rem 0;
}

.feature-nav-card-teal {
    background-color: #FFFFFF;
    border: 1px solid #D3E3E4;
    border-top: 4px solid #0D5C63;
    border-radius: 14px;
    padding: 1.25rem 1.35rem;
    height: 100%;
    box-shadow: 0 2px 10px rgba(13, 92, 99, 0.04);
}

.feature-nav-card-coral {
    background-color: #FFFFFF;
    border: 1px solid #D3E3E4;
    border-top: 4px solid #D95D39;
    border-radius: 14px;
    padding: 1.25rem 1.35rem;
    height: 100%;
    box-shadow: 0 2px 10px rgba(217, 93, 57, 0.05);
}

.feature-nav-title {
    color: #0D5C63;
    font-size: 1.05rem;
    font-weight: 700;
    margin-bottom: 0.45rem;
}

.feature-nav-text {
    color: #5A7175;
    font-size: 0.92rem;
    line-height: 1.55;
    margin-bottom: 0.75rem;
}

.feature-nav-hint-teal {
    display: inline-block;
    background-color: #EAF4F4;
    color: #0D5C63;
    font-size: 0.78rem;
    font-weight: 700;
    padding: 0.22rem 0.65rem;
    border-radius: 6px;
}

.feature-nav-hint-coral {
    display: inline-block;
    background-color: #FDF1ED;
    color: #D95D39;
    font-size: 0.78rem;
    font-weight: 700;
    padding: 0.22rem 0.65rem;
    border-radius: 6px;
}

.summary-pill-bar {
    background-color: #EAF4F4;
    border: 1px solid #D3E3E4;
    border-left: 4px solid #D95D39;
    border-radius: 10px;
    padding: 0.7rem 1rem;
    margin-top: 0.75rem;
    font-size: 0.88rem;
    color: #1B3438;
}

.summary-pill-bar strong {
    color: #0D5C63;
}

.result-card-high {
    background-color: #FFFFFF;
    border: 1px solid #F3D5CB;
    border-top: 5px solid #D95D39;
    border-radius: 16px;
    padding: 1.6rem 1.8rem;
    box-shadow: 0 6px 20px rgba(217, 93, 57, 0.09);
    margin-top: 1rem;
    margin-bottom: 1rem;
}

.result-card-low {
    background-color: #FFFFFF;
    border: 1px solid #D3E3E4;
    border-top: 5px solid #0D5C63;
    border-radius: 16px;
    padding: 1.6rem 1.8rem;
    box-shadow: 0 6px 20px rgba(13, 92, 99, 0.08);
    margin-top: 1rem;
    margin-bottom: 1rem;
}

.result-status-high {
    display: inline-block;
    background-color: #FDF1ED;
    color: #D95D39;
    border: 1px solid #F3D5CB;
    border-radius: 8px;
    padding: 0.35rem 0.85rem;
    font-size: 0.82rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    margin-bottom: 0.65rem;
}

.result-status-low {
    display: inline-block;
    background-color: #EAF4F4;
    color: #0D5C63;
    border: 1px solid #D3E3E4;
    border-radius: 8px;
    padding: 0.35rem 0.85rem;
    font-size: 0.82rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    margin-bottom: 0.65rem;
}

.result-headline {
    color: #0D5C63;
    font-size: 1.4rem;
    font-weight: 800;
    margin: 0 0 0.35rem 0;
}

.result-subtext {
    color: #5A7175;
    font-size: 0.92rem;
    margin: 0;
}

.info-list-card-teal {
    background-color: #FFFFFF;
    border: 1px solid #D3E3E4;
    border-left: 4px solid #0D5C63;
    border-radius: 12px;
    padding: 0.85rem 1.05rem;
    margin-bottom: 0.65rem;
}

.info-list-card-coral {
    background-color: #FFFFFF;
    border: 1px solid #D3E3E4;
    border-left: 4px solid #D95D39;
    border-radius: 12px;
    padding: 0.85rem 1.05rem;
    margin-bottom: 0.65rem;
}

.info-list-title {
    color: #0D5C63;
    font-weight: 700;
    font-size: 0.95rem;
    margin-bottom: 0.2rem;
}

.info-list-desc {
    color: #5A7175;
    font-size: 0.88rem;
    margin: 0;
}
</style>
""", unsafe_allow_html=True)


@st.cache_resource
def get_model_bundle():
    return load_model_bundle()


def render_section_header(step_label: str, title: str, description: str, accent: str = "teal"):
    badge_class = "section-badge-coral" if accent == "coral" else "section-badge-teal"
    st.markdown(f"""
        <div class="section-header-row">
            <span class="{badge_class}">{step_label}</span>
            <h3 class="section-title">{title}</h3>
        </div>
        <p class="section-desc">{description}</p>
    """, unsafe_allow_html=True)


# ---------------------------------------------------------------------------
# Sidebar Navigation (Exact navigation options preserved)
# ---------------------------------------------------------------------------
st.sidebar.markdown("""
<div class="sidebar-brand">
    <div class="sidebar-logo-badge">🏥</div>
    <div>
        <div class="nav-heading">Readmission AI</div>
        <div class="nav-caption">Clinical Risk System</div>
    </div>
</div>
""", unsafe_allow_html=True)

NAV_LABELS = {
    "Home": "🏠  Home",
    "Predict Readmission": "🩺  Predict Readmission",
    "Model Comparison": "📊  Model Comparison",
    "About the Project": "ℹ️  About the Project"
}

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Home",
        "Predict Readmission",
        "Model Comparison",
        "About the Project"
    ],
    format_func=lambda opt: NAV_LABELS[opt],
    label_visibility="visible"
)

st.sidebar.markdown("""
<div class="sidebar-footer">
    <span class="sidebar-footer-badge">● Model Pipeline Ready</span>
    <div class="sidebar-footer-row"><span>Selected Model</span><strong>Random Forest</strong></div>
    <div class="sidebar-footer-row"><span>Input Features</span><strong>44 Clinical</strong></div>
    <div class="sidebar-footer-row"><span>Mode</span><strong>Research Prototype</strong></div>
</div>
""", unsafe_allow_html=True)


# ===========================================================================
# HOME PAGE
# ===========================================================================
if page == "Home":

    st.markdown("""
        <div class="hero-card">
            <span class="hero-badge">Healthcare AI Research Dashboard</span>
            <h1 class="hero-title">Hospital Readmission Prediction</h1>
            <p class="hero-subtitle">
                Machine Learning-Based Prediction of 30-Day Hospital Readmission
                in Diabetic Patients using discharge-time clinical and encounter records.
            </p>
        </div>
    """, unsafe_allow_html=True)

    st.subheader("Project at a Glance")

    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Dataset Records", "101,766")
    with col2:
        st.metric("Input Features", "44")
    with col3:
        st.metric("ML Algorithms", "10")
    with col4:
        st.metric("Selected Features", "500")

    st.write("")

    info_col1, info_col2 = st.columns(2)
    with info_col1:
        st.markdown("""
        <div class="info-list-card-teal" style="height: 100%; margin-bottom: 0;">
            <div class="info-list-title">Feature Information</div>
            <p class="info-list-desc">
                The dataset contains <strong>44 original input features</strong>. After preprocessing,
                categorical variables are converted into numerical features using One-Hot Encoding,
                resulting in <strong>2,414 transformed features</strong>. ANOVA F-test feature selection
                then selects the top <strong>500 features</strong> for model training and prediction.
            </p>
        </div>
        """, unsafe_allow_html=True)

    with info_col2:
        st.markdown("""
        <div class="info-list-card-coral" style="height: 100%; margin-bottom: 0;">
            <div class="info-list-title">Final Prediction Model: Random Forest</div>
            <p class="info-list-desc">
                All <strong>10 machine learning algorithms</strong> were trained and evaluated on the
                prepared dataset, and <strong>Random Forest</strong> was selected as the final model
                for generating predictions on new patient data.
            </p>
        </div>
        """, unsafe_allow_html=True)

    st.write("")

    with st.container(border=True):
        st.subheader("Project Overview")
        st.write("""
        This application uses Machine Learning to estimate the
        likelihood of a diabetic patient being readmitted to the
        hospital within 30 days.

        Explore the project methodology, compare machine learning
        models, and generate predictions using the selected
        Random Forest model.
        """)

    st.write("")
    st.subheader("Explore the Application")

    col1, col2 = st.columns(2)
    with col1:
        st.markdown("""
        <div class="feature-nav-card-teal">
            <div class="feature-nav-title">🩺 Patient Prediction</div>
            <div class="feature-nav-text">
                Enter hospital encounter information and generate a 30-day
                readmission prediction using the saved Random Forest pipeline.
            </div>
            <span class="feature-nav-hint-teal">Sidebar → Predict Readmission</span>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="feature-nav-card-coral">
            <div class="feature-nav-title">📊 Model Comparison</div>
            <div class="feature-nav-text">
                Explore the performance of all 10 trained Machine Learning
                algorithms across Accuracy, Precision, Recall, F1, ROC-AUC, and PR-AUC.
            </div>
            <span class="feature-nav-hint-coral">Sidebar → Model Comparison</span>
        </div>
        """, unsafe_allow_html=True)

    st.write("")

    col3, col4 = st.columns(2)
    with col3:
        st.markdown("""
        <div class="feature-nav-card-coral">
            <div class="feature-nav-title">🔬 Project Methodology</div>
            <div class="feature-nav-text">
                Understand data preprocessing, ANOVA F-test feature selection,
                Random Oversampling class balancing, and model evaluation.
            </div>
            <span class="feature-nav-hint-coral">Sidebar → About the Project</span>
        </div>
        """, unsafe_allow_html=True)

    with col4:
        st.markdown("""
        <div class="feature-nav-card-teal">
            <div class="feature-nav-title">ℹ️ About the Project</div>
            <div class="feature-nav-text">
                Learn about the Diabetes 130-US Hospitals dataset, research
                objectives, evaluation metrics, and project limitations.
            </div>
            <span class="feature-nav-hint-teal">Sidebar → About the Project</span>
        </div>
        """, unsafe_allow_html=True)

    st.write("")

    st.info(
        "Educational research prototype only. "
        "Predictions are not clinically validated and "
        "must not be used for clinical decisions."
    )

    st.stop()


# ===========================================================================
# MODEL COMPARISON PAGE
# ===========================================================================
elif page == "Model Comparison":

    st.markdown("""
        <div class="page-header">
            <div class="page-header-eyebrow">Benchmark Evaluation</div>
            <h1 class="page-header-title">📊 Model Performance Comparison</h1>
            <p class="page-header-desc">
                Compare the performance of all 10 Machine Learning algorithms evaluated on 30-day readmission prediction.
            </p>
        </div>
    """, unsafe_allow_html=True)

    # Actual results from model evaluation (unchanged)
    results = {
        "Model": [
            "Logistic Regression",
            "KNN",
            "SVM",
            "Decision Tree",
            "Random Forest",
            "Naive Bayes",
            "AdaBoost",
            "Gradient Boosting",
            "ANN",
            "Stacking"
        ],
        "Accuracy": [
            66.41, 75.22, 66.62, 68.66, 70.25,
            73.95, 84.93, 85.49, 80.03, 84.28
        ],
        "Precision": [
            18.30, 15.42, 18.31, 17.38, 19.95,
            19.41, 21.24, 28.77, 20.69, 26.92
        ],
        "Recall": [
            58.04, 27.21, 57.55, 48.17, 55.31,
            42.36, 12.95, 20.34, 27.87, 23.87
        ],
        "F1 Score": [
            27.83, 19.68, 27.78, 25.54, 29.32,
            26.63, 16.09, 23.83, 23.75, 25.30
        ],
        "ROC-AUC": [
            68.05, 58.69, 67.95, 60.18, 69.01,
            66.75, 64.55, 68.07, 63.75, 68.33
        ],
        "PR-AUC": [
            22.76, 15.16, 22.41, 16.76, 23.71,
            19.77, 16.73, 23.12, 18.33, 22.47
        ]
    }

    results_df = pd.DataFrame(results)

    # Top Highlight Metric Cards
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Highest F1 Score", "Random Forest", "29.32%")
    with col2:
        st.metric("Highest Recall", "Logistic Regression", "58.04%")
    with col3:
        st.metric("Highest Accuracy", "Gradient Boosting", "85.49%")

    st.write("")

    with st.container(border=True):
        st.subheader("Performance Metrics Table")
        st.dataframe(
            results_df,
            use_container_width=True,
            hide_index=True,
            column_config={
                "Accuracy": st.column_config.NumberColumn(format="%.2f%%"),
                "Precision": st.column_config.NumberColumn(format="%.2f%%"),
                "Recall": st.column_config.NumberColumn(format="%.2f%%"),
                "F1 Score": st.column_config.NumberColumn(format="%.2f%%"),
                "ROC-AUC": st.column_config.NumberColumn(format="%.2f%%"),
                "PR-AUC": st.column_config.NumberColumn(format="%.2f%%")
            }
        )

    st.write("")

    with st.container(border=True):
        st.subheader("F1 Score Comparison")
        st.caption("Random Forest (highlighted in coral) achieved the highest F1 Score at 29.32%.")

        fig_f1, ax_f1 = plt.subplots(figsize=(9, 4.4))
        fig_f1.patch.set_facecolor("#FFFFFF")
        ax_f1.set_facecolor("#FFFFFF")

        models_list = results_df["Model"].tolist()
        f1_scores = results_df["F1 Score"].tolist()
        bar_colors = [
            "#D95D39" if m == "Random Forest" else "#0D5C63"
            for m in models_list
        ]

        bars = ax_f1.barh(models_list, f1_scores, color=bar_colors, height=0.62)
        ax_f1.invert_yaxis()
        ax_f1.set_xlim(0, 34)
        ax_f1.set_xlabel("F1 Score (%)", color="#1B3438", fontweight="bold", fontsize=10)
        ax_f1.grid(axis="x", linestyle="--", alpha=0.65, color="#D3E3E4")
        ax_f1.set_axisbelow(True)

        for spine in ["top", "right"]:
            ax_f1.spines[spine].set_visible(False)
        ax_f1.spines["left"].set_color("#D3E3E4")
        ax_f1.spines["bottom"].set_color("#D3E3E4")
        ax_f1.tick_params(colors="#1B3438", labelsize=9.5)

        for bar, score, model_name in zip(bars, f1_scores, models_list):
            label_color = "#D95D39" if model_name == "Random Forest" else "#0D5C63"
            ax_f1.text(
                score + 0.45,
                bar.get_y() + bar.get_height() / 2,
                f"{score:.2f}%",
                va="center",
                ha="left",
                color=label_color,
                fontweight="bold",
                fontsize=9
            )

        plt.tight_layout()
        st.pyplot(fig_f1)
        plt.close(fig_f1)

    st.write("")

    with st.container(border=True):
        st.subheader("Confusion Matrix Analysis")

        confusion_matrices = {
            "Logistic Regression": [[12199, 5884], [953, 1318]],
            "KNN": [[14692, 3391], [1653, 618]],
            "SVM": [[12252, 5831], [964, 1307]],
            "Decision Tree": [[12881, 5202], [1177, 1094]],
            "Random Forest": [[13043, 5040], [1015, 1256]],
            "Naive Bayes": [[14090, 3993], [1309, 962]],
            "AdaBoost": [[16993, 1090], [1977, 294]],
            "Gradient Boosting": [[16939, 1144], [1809, 462]],
            "ANN": [[15656, 2427], [1638, 633]],
            "Stacking": [[16612, 1471], [1729, 542]]
        }

        selected_model = st.selectbox(
            "Select a model to view its Confusion Matrix:",
            list(confusion_matrices.keys()),
            index=4
        )

        cm = confusion_matrices[selected_model]
        tn, fp = cm[0]
        fn, tp = cm[1]

        cm_col, stats_col = st.columns([1.25, 1])

        with cm_col:
            fig, ax = plt.subplots(figsize=(6, 4.2))
            fig.patch.set_facecolor("#FFFFFF")
            ax.set_facecolor("#FFFFFF")

            teal_cmap = sns.light_palette("#0D5C63", as_cmap=True)
            sns.heatmap(
                cm,
                annot=True,
                fmt="d",
                cmap=teal_cmap,
                linewidths=2,
                linecolor="#FFFFFF",
                cbar=True,
                xticklabels=["No Readmission", "Readmission"],
                yticklabels=["No Readmission", "Readmission"],
                ax=ax
            )

            ax.set_xlabel("Predicted Label", color="#1B3438", fontweight="bold", fontsize=10)
            ax.set_ylabel("Actual Label", color="#1B3438", fontweight="bold", fontsize=10)
            ax.set_title(
                f"{selected_model} Confusion Matrix",
                color="#0D5C63",
                fontweight="bold",
                fontsize=12,
                pad=12
            )
            ax.tick_params(colors="#1B3438", labelsize=9.5)

            plt.tight_layout()
            st.pyplot(fig)
            plt.close(fig)

            st.caption(
                "Rows represent actual classes and columns represent predicted classes."
            )

        with stats_col:
            m_col1, m_col2 = st.columns(2)
            with m_col1:
                st.metric("Correctly Identified Readmissions", tp)
                st.metric("Missed Readmissions", fn)
            with m_col2:
                st.metric("Correctly Identified Non-Readmissions", tn)
                st.metric("False Readmission Predictions", fp)

    st.write("")

    with st.container(border=True):
        st.subheader("Key Findings")
        st.info(
            "Random Forest achieved the highest F1 Score, ROC-AUC "
            "and PR-AUC among the evaluated models."
        )
        st.warning(
            "The dataset is imbalanced. Accuracy alone is not sufficient "
            "to evaluate readmission prediction performance. "
            "These are experimental results, not clinical validation."
        )
        st.caption(
            "Note: The models were not all trained on identical-sized "
            "training samples, so their comparisons have this limitation."
        )

    st.stop()


# ===========================================================================
# ABOUT PAGE
# ===========================================================================
elif page == "About the Project":

    st.markdown("""
        <div class="page-header">
            <div class="page-header-eyebrow">Research Documentation</div>
            <h1 class="page-header-title">ℹ️ About the Project</h1>
            <p class="page-header-desc">
                Learn about the research, dataset, methodology, and Machine Learning techniques used in this project.
            </p>
        </div>
    """, unsafe_allow_html=True)

    # 1. Project Overview
    with st.container(border=True):
        st.header("1. Project Overview")
        st.write("""
        **Project Title:** Machine Learning-Based Prediction of
        30-Day Hospital Readmission in Diabetic Patients.

        **Objective:** To develop and evaluate machine learning
        models that estimate whether a diabetic patient will be
        readmitted to the hospital within 30 days using hospital
        encounter information available at discharge.
        """)

    st.write("")

    # 2. Dataset Information
    with st.container(border=True):
        st.header("2. Dataset Information")

        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Total Records", "101,766")
        with col2:
            st.metric("Original Features", "47")
        with col3:
            st.metric("Final Input Features", "44")

        st.write("")
        st.write("""
        **Dataset Name:** Diabetes 130-US Hospitals Dataset

        **Source:** UCI Machine Learning Repository

        **Time Period:** 1999–2008

        The dataset contains hospital encounter records of
        diabetic patients from 130 US hospitals.
        """)

    st.write("")

    # 3. Target Variable Definition
    with st.container(border=True):
        st.header("3. Target Variable Definition")
        st.write(
            "The model performs **binary classification** to estimate "
            "the likelihood of hospital readmission within 30 days:"
        )

        t_col1, t_col2 = st.columns(2)
        with t_col1:
            st.markdown("""
            <div class="info-list-card-coral">
                <div class="info-list-title">Class 1 — Readmitted Within 30 Days</div>
                <p class="info-list-desc">
                    Patient encounter recorded as readmitted in less than 30 days (<code>&lt;30</code>).
                </p>
            </div>
            """, unsafe_allow_html=True)
        with t_col2:
            st.markdown("""
            <div class="info-list-card-teal">
                <div class="info-list-title">Class 0 — Not Readmitted Within 30 Days</div>
                <p class="info-list-desc">
                    Patient encounter recorded as not readmitted (<code>NO</code>) or readmitted after 30 days (<code>&gt;30</code>).
                </p>
            </div>
            """, unsafe_allow_html=True)

    st.write("")

    # 4. Project Methodology
    with st.container(border=True):
        st.header("4. Project Methodology")

        methodology = [
            (
                "Data Preprocessing",
                "- **Numerical missing values:** Handled using median imputation.\n"
                "- **Categorical missing values:** Replaced with the category `Missing`.\n"
                "- **Numerical scaling:** Standardized using `StandardScaler`.\n"
                "- **Categorical encoding:** Encoded using `OneHotEncoder`."
            ),
            (
                "Feature Selection",
                "- **Technique:** `SelectKBest`\n"
                "- **Statistical method:** ANOVA F-test\n"
                "- **Selected features:** `500`\n\n"
                "Feature selection reduces the number of transformed features (from 2,414 down to 500) used by the models."
            ),
            (
                "Class Imbalance Handling",
                "- **Technique:** `RandomOverSampler`\n"
                "- **Sampling strategy:** `0.5`\n"
                "- **Application scope:** Applied only to the training data.\n\n"
                "Test data remained unchanged to preserve realistic evaluation."
            ),
            (
                "Train-Test Split",
                "- **Training data:** 80%\n"
                "- **Testing data:** 20%\n"
                "- **Method:** Stratified train-test split\n"
                "- **Random state:** `42`"
            ),
            (
                "Model Training and Evaluation",
                "All 10 required machine learning algorithms were trained and evaluated using the prepared dataset."
            )
        ]

        for title, description in methodology:
            with st.expander(title):
                st.markdown(description)

    st.write("")

    # 5. Machine Learning Algorithms
    with st.container(border=True):
        st.header("5. Machine Learning Algorithms")

        algorithms = [
            "Logistic Regression",
            "K-Nearest Neighbors (KNN)",
            "Support Vector Machine (SVM)",
            "Decision Tree",
            "Random Forest",
            "Naive Bayes",
            "AdaBoost",
            "Gradient Boosting",
            "Artificial Neural Network (ANN)",
            "Stacking Classifier"
        ]

        col1, col2 = st.columns(2)
        for index, algorithm in enumerate(algorithms):
            card_cls = "info-list-card-teal" if index % 2 == 0 else "info-list-card-coral"
            with (col1 if index % 2 == 0 else col2):
                st.markdown(f"""
                    <div class="{card_cls}">
                        <div class="info-list-title">{index + 1}. {algorithm}</div>
                    </div>
                """, unsafe_allow_html=True)

    st.write("")

    # 6. Evaluation Metrics
    with st.container(border=True):
        st.header("6. Evaluation Metrics")

        metrics = {
            "Accuracy": "Overall proportion of correct predictions.",
            "Precision": "Proportion of predicted readmissions that were actual readmissions.",
            "Recall": "Proportion of actual readmissions correctly identified.",
            "F1 Score": "Harmonic mean of precision and recall.",
            "ROC-AUC": "Measures the model's ability to distinguish between the two classes.",
            "PR-AUC": "Summarizes the precision-recall trade-off."
        }

        m_col1, m_col2 = st.columns(2)
        for idx, (metric, description) in enumerate(metrics.items()):
            card_cls = "info-list-card-teal" if idx % 2 == 0 else "info-list-card-coral"
            with (m_col1 if idx % 2 == 0 else m_col2):
                st.markdown(f"""
                    <div class="{card_cls}">
                        <div class="info-list-title">{metric}</div>
                        <p class="info-list-desc">{description}</p>
                    </div>
                """, unsafe_allow_html=True)

        st.write("")
        st.info(
            "Confusion matrices were also used to examine true positives, "
            "true negatives, false positives, and false negatives."
        )

    st.write("")

    # 7. Model Selection
    with st.container(border=True):
        st.header("7. Model Selection")
        st.write(
            "All 10 machine learning algorithms were evaluated and compared. "
            "**Random Forest** was selected as the final prediction model because "
            "it achieved the highest **F1 Score**, **ROC-AUC**, and **PR-AUC** "
            "among the evaluated models."
        )

        rf_col1, rf_col2, rf_col3 = st.columns(3)
        with rf_col1:
            st.metric("Accuracy", "70.25%")
            st.metric("F1 Score", "29.32%")
        with rf_col2:
            st.metric("Precision", "19.95%")
            st.metric("ROC-AUC", "0.6901")
        with rf_col3:
            st.metric("Recall", "55.31%")
            st.metric("PR-AUC", "0.2371")

        st.write("")
        st.caption(
            "The Streamlit prediction interface uses the saved Random Forest model, "
            "while the Model Comparison page displays the evaluation results of all 10 algorithms."
        )

    st.write("")

    # 8. Privacy Considerations
    with st.container(border=True):
        st.header("8. Privacy Considerations")
        st.write(
            "This project uses a publicly available dataset from the UCI Machine Learning "
            "Repository for academic and educational research. The application is an "
            "educational prototype and is not intended to collect or store real patient "
            "medical records. Users should avoid entering identifiable or confidential "
            "patient information."
        )

    st.write("")

    # 9. Fairness Considerations
    with st.container(border=True):
        st.header("9. Fairness Considerations")
        st.write(
            "The dataset contains demographic information such as age, gender, and race. "
            "Machine learning models may perform differently across demographic groups. "
            "This project does not establish that the models are fair across all patient "
            "populations. Further subgroup evaluation and independent validation would be "
            "required before any real-world application."
        )

    st.write("")

    # 10. Limitations
    with st.container(border=True):
        st.header("10. Limitations")
        st.warning("""
        - The dataset covers US hospitals from 1999–2008 and may not represent current healthcare practices.
        - The target classes are imbalanced.
        - The train-test split was encounter-level rather than patient-level, so encounters from the same patient may appear in both sets.
        - Some algorithms were trained using smaller training subsets, so their training conditions were not identical.
        - The models have not been externally validated on independent hospital data.
        - Model performance does not establish clinical validity.
        - The system is an educational research prototype.
        """)

    st.write("")

    # 11. Important Disclaimer
    with st.container(border=True):
        st.header("11. Important Disclaimer")
        st.info("""
        This application is developed for academic and educational
        research purposes only.

        Its predictions are not clinically validated and must not
        be used for medical diagnosis, treatment, or patient-care
        decisions.
        """)
        st.caption(
            "Machine Learning-Based Prediction of 30-Day Hospital "
            "Readmission in Diabetic Patients"
        )

    st.stop()


# ===========================================================================
# PREDICT READMISSION PAGE
# ===========================================================================
st.markdown("""
    <div class="page-header">
        <div class="page-header-eyebrow">Clinical Encounter Assessment</div>
        <h1 class="page-header-title">🏥 Hospital Readmission Prediction</h1>
        <p class="page-header-desc">
            Machine Learning-Based Prediction of 30-Day Hospital Readmission.
            This application uses Machine Learning to estimate the likelihood
            of a diabetic patient being readmitted to the hospital within 30 days.
        </p>
    </div>
""", unsafe_allow_html=True)

try:
    bundle = get_model_bundle()

    st.success("Random Forest model connected successfully!")

    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Selected Model", bundle["model_name"])
    with col2:
        st.metric("Input Features", len(bundle["feature_columns"]))
    with col3:
        st.metric("Prediction Window", "30 Days")

    st.write("")

    # Get categories learned by the trained encoder
    encoder = (
        bundle["preprocessor"]
        .named_transformers_["cat"]
        .named_steps["encoder"]
    )

    categorical_columns = bundle["categorical_columns"]

    category_options = {
        column: categories.tolist()
        for column, categories in zip(
            categorical_columns,
            encoder.categories_
        )
    }

    # 1. Patient Information
    with st.container(border=True):
        render_section_header(
            "01",
            "Patient Information",
            "Enter the patient's basic demographic information.",
            accent="teal"
        )

        col1, col2, col3 = st.columns(3)
        with col1:
            race = st.selectbox(
                "Race",
                category_options["race"]
            )
        with col2:
            gender = st.selectbox(
                "Gender",
                category_options["gender"]
            )
        with col3:
            age = st.selectbox(
                "Age Group",
                category_options["age"]
            )

        st.markdown(f"""
            <div class="summary-pill-bar">
                <strong>Selected Patient Information:</strong>
                &nbsp;&nbsp;Race: <strong>{race}</strong>
                &nbsp;|&nbsp; Gender: <strong>{gender}</strong>
                &nbsp;|&nbsp; Age Group: <strong>{age}</strong>
            </div>
        """, unsafe_allow_html=True)

    st.write("")

    # 2. Admission Information
    with st.container(border=True):
        render_section_header(
            "02",
            "Admission Information",
            "Enter the hospital encounter admission, discharge, payer, and specialty details.",
            accent="coral"
        )

        col1, col2, col3 = st.columns(3)
        with col1:
            admission_type_id = st.selectbox(
                "Admission Type ID",
                category_options["admission_type_id"]
            )
        with col2:
            discharge_disposition_id = st.selectbox(
                "Discharge Disposition ID",
                category_options["discharge_disposition_id"]
            )
        with col3:
            admission_source_id = st.selectbox(
                "Admission Source ID",
                category_options["admission_source_id"]
            )

        col1, col2 = st.columns(2)
        with col1:
            payer_code = st.selectbox(
                "Payer Code",
                category_options["payer_code"]
            )
        with col2:
            medical_specialty = st.selectbox(
                "Medical Specialty",
                category_options["medical_specialty"]
            )

    st.write("")

    # 3. Hospital Stay Details
    with st.container(border=True):
        render_section_header(
            "03",
            "Hospital Stay Details",
            "Enter length of stay, procedures, medications, and diagnosis counts.",
            accent="teal"
        )

        col1, col2, col3 = st.columns(3)
        with col1:
            time_in_hospital = st.number_input(
                "Time in Hospital (days)",
                min_value=1,
                max_value=14,
                value=4,
                step=1
            )
        with col2:
            num_lab_procedures = st.number_input(
                "Number of Lab Procedures",
                min_value=1,
                max_value=132,
                value=44,
                step=1
            )
        with col3:
            num_procedures = st.number_input(
                "Number of Procedures",
                min_value=0,
                max_value=6,
                value=1,
                step=1
            )

        col1, col2 = st.columns(2)
        with col1:
            num_medications = st.number_input(
                "Number of Medications",
                min_value=1,
                max_value=81,
                value=15,
                step=1
            )
        with col2:
            number_diagnoses = st.number_input(
                "Number of Diagnoses",
                min_value=1,
                max_value=16,
                value=8,
                step=1
            )

    st.write("")

    # 4. Previous Hospital Visits
    with st.container(border=True):
        render_section_header(
            "04",
            "Previous Hospital Visits",
            "Enter the patient's recorded outpatient, emergency, and inpatient visit counts.",
            accent="coral"
        )

        col1, col2, col3 = st.columns(3)
        with col1:
            number_outpatient = st.number_input(
                "Previous Outpatient Visits",
                min_value=0,
                max_value=42,
                value=0,
                step=1
            )
        with col2:
            number_emergency = st.number_input(
                "Previous Emergency Visits",
                min_value=0,
                max_value=76,
                value=0,
                step=1
            )
        with col3:
            number_inpatient = st.number_input(
                "Previous Inpatient Visits",
                min_value=0,
                max_value=21,
                value=0,
                step=1
            )

    st.write("")

    # 5. Diagnosis Information
    with st.container(border=True):
        render_section_header(
            "05",
            "Diagnosis Information",
            "Enter the patient's primary, secondary, and additional diagnosis codes.",
            accent="teal"
        )

        col1, col2, col3 = st.columns(3)
        with col1:
            diag_1 = st.selectbox(
                "Primary Diagnosis",
                category_options["diag_1"],
                help="Search and select the primary diagnosis code."
            )
        with col2:
            diag_2 = st.selectbox(
                "Secondary Diagnosis",
                category_options["diag_2"],
                help="Search and select the secondary diagnosis code."
            )
        with col3:
            diag_3 = st.selectbox(
                "Additional Diagnosis",
                category_options["diag_3"],
                help="Search and select the additional diagnosis code."
            )

    st.write("")

    # 6. Laboratory Results
    with st.container(border=True):
        render_section_header(
            "06",
            "Laboratory Results",
            "Select the recorded glucose serum and HbA1c test results.",
            accent="coral"
        )

        col1, col2 = st.columns(2)
        with col1:
            max_glu_serum = st.selectbox(
                "Maximum Glucose Serum",
                category_options["max_glu_serum"]
            )
        with col2:
            A1Cresult = st.selectbox(
                "HbA1c Test Result",
                category_options["A1Cresult"]
            )

    st.write("")

    # 7. Medication Information
    with st.container(border=True):
        render_section_header(
            "07",
            "Medication Information",
            "Select the medication status recorded during the hospital encounter.",
            accent="teal"
        )

        medication_features = [
            "metformin",
            "repaglinide",
            "nateglinide",
            "chlorpropamide",
            "glimepiride",
            "acetohexamide",
            "glipizide",
            "glyburide",
            "tolbutamide",
            "pioglitazone",
            "rosiglitazone",
            "acarbose",
            "miglitol",
            "troglitazone",
            "tolazamide",
            "insulin",
            "glyburide-metformin",
            "glipizide-metformin",
            "glimepiride-pioglitazone",
            "metformin-rosiglitazone",
            "metformin-pioglitazone",
            "change",
            "diabetesMed"
        ]

        medication_values = {}
        medication_columns = st.columns(3)

        for index, feature in enumerate(medication_features):
            with medication_columns[index % 3]:
                label = feature.replace("-", " ").title()
                medication_values[feature] = st.selectbox(
                    label,
                    category_options[feature],
                    key=f"med_{feature}"
                )

        st.write("")
        st.info(
            "Medication options represent recorded status or changes, "
            "not medication dosage."
        )

    st.write("")

    # Generate Prediction
    with st.container(border=True):
        st.subheader("Generate Prediction")
        st.write(
            "Review the patient information above and click the button "
            "to generate a prediction."
        )

        predict_clicked = st.button(
            "Predict 30-Day Readmission",
            type="primary",
            use_container_width=True
        )

    if predict_clicked:

        # Collect all 44 input features
        input_data = {
            "race": race,
            "gender": gender,
            "age": age,
            "admission_type_id": admission_type_id,
            "discharge_disposition_id": discharge_disposition_id,
            "admission_source_id": admission_source_id,
            "time_in_hospital": time_in_hospital,
            "payer_code": payer_code,
            "medical_specialty": medical_specialty,
            "num_lab_procedures": num_lab_procedures,
            "num_procedures": num_procedures,
            "num_medications": num_medications,
            "number_outpatient": number_outpatient,
            "number_emergency": number_emergency,
            "number_inpatient": number_inpatient,
            "diag_1": diag_1,
            "diag_2": diag_2,
            "diag_3": diag_3,
            "number_diagnoses": number_diagnoses,
            "max_glu_serum": max_glu_serum,
            "A1Cresult": A1Cresult,
            **medication_values
        }

        # Create DataFrame in the exact training feature order
        input_df = pd.DataFrame(
            [input_data],
            columns=bundle["feature_columns"]
        )

        # Apply saved preprocessing
        processed_input = bundle["preprocessor"].transform(input_df)

        # Apply saved feature selection
        selected_input = bundle["feature_selector"].transform(
            processed_input
        )

        # Generate Random Forest prediction
        prediction = bundle["model"].predict(selected_input)[0]

        # Get class probabilities
        probabilities = bundle["model"].predict_proba(selected_input)[0]

        positive_index = list(bundle["model"].classes_).index(1)
        readmission_score = probabilities[positive_index] * 100
        non_readmission_score = 100 - readmission_score

        if prediction == 1:
            card_cls = "result-card-high"
            status_badge = '<span class="result-status-high">Elevated Readmission Likelihood</span>'
            headline = "Model Prediction: Readmission within 30 days"
        else:
            card_cls = "result-card-low"
            status_badge = '<span class="result-status-low">Lower Readmission Likelihood</span>'
            headline = "Model Prediction: No readmission within 30 days"

        st.markdown(f"""
            <div class="{card_cls}">
                {status_badge}
                <h2 class="result-headline">{headline}</h2>
                <p class="result-subtext">
                    Generated by the saved {bundle["model_name"]} model using all 44 encounter features.
                </p>
            </div>
        """, unsafe_allow_html=True)

        if prediction == 1:
            st.warning("Model Prediction: Readmission within 30 days")
        else:
            st.success("Model Prediction: No readmission within 30 days")

        res_col1, res_col2 = st.columns(2)
        with res_col1:
            st.metric(
                "Model Estimated Readmission Score",
                f"{readmission_score:.2f}%"
            )
        with res_col2:
            st.metric(
                "Estimated Non-Readmission Score",
                f"{non_readmission_score:.2f}%"
            )

        st.progress(float(readmission_score / 100))

        st.caption(
            "This percentage is the Random Forest model's estimated "
            "probability, not a clinically validated patient risk."
        )

        st.info(
            "Educational research prototype only. "
            "This prediction must not be used for clinical decisions."
        )

except Exception as e:
    st.error(f"Unable to load model: {e}")
