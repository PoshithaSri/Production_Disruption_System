
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import hashlib
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor

# =====================================================
# 1. PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="Production Intelligence Platform",
    page_icon="🏭",
    layout="wide"
)

# =====================================================
# 2. PROFESSIONAL LIGHT THEME
# =====================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Manrope:wght@500;600;700;800&display=swap');
:root { --ink:#14243A; --muted:#66778C; --paper:#F3F6FA; --card:#FFFFFF; --line:#E1E8F0; --teal:#087F8C; --teal-dark:#06636D; --mint:#DDF5F1; --navy:#10263D; }
html, body, [class*="css"] { font-family:'DM Sans',sans-serif; }
.stApp { background: radial-gradient(circle at 85% 0%, #E6F4F4 0, transparent 28%), var(--paper); color:var(--ink); }
.main .block-container { max-width:1500px; padding-top:1.65rem; padding-bottom:3rem; }
h1,h2,h3,h4 { color:var(--ink)!important; font-family:'Manrope','DM Sans',sans-serif!important; letter-spacing:-.035em; font-weight:800!important; }
h1 { font-size:2.15rem!important; }
h2 { font-size:1.55rem!important; }
h3 { font-size:1.12rem!important; }
p, label, .stMarkdown { color:#34465B; }
[data-testid="stSidebar"] { background:linear-gradient(180deg,#10263D 0%,#173B50 100%)!important; border-right:1px solid #25465B; }
[data-testid="stSidebar"] * { color:#EAF3F7!important; }
[data-testid="stSidebar"] [data-testid="stRadio"] label { padding:.55rem .7rem; border-radius:9px; margin:.12rem 0; transition:all .2s ease; }
[data-testid="stSidebar"] [data-testid="stRadio"] label:hover { background:rgba(255,255,255,.10); }
[data-testid="stSidebar"] [data-testid="stRadio"] [aria-checked="true"] + div { color:#7DE0D2!important; }
[data-testid="stSidebar"] hr { border-color:rgba(255,255,255,.16)!important; }
[data-testid="stSidebar"] button { background:#087F8C!important; border:1px solid #2CA6A5!important; }
[data-testid="stMetric"] { background:var(--card)!important; border:1px solid var(--line)!important; border-radius:15px!important; padding:17px 19px!important; box-shadow:0 7px 22px rgba(19,44,69,.045)!important; position:relative; overflow:hidden; }
[data-testid="stMetric"]:before { content:''; position:absolute; left:0; top:0; bottom:0; width:4px; background:linear-gradient(180deg,#0A9B9B,#74D4C5); }
[data-testid="stMetricLabel"], [data-testid="stMetricLabel"] p { color:var(--muted)!important; font-size:.82rem!important; font-weight:600!important; }
[data-testid="stMetricValue"], [data-testid="stMetricValue"] div { color:var(--ink)!important; font-family:'Manrope',sans-serif!important; font-weight:800!important; }
.stButton button, .stDownloadButton button, [data-testid="stFormSubmitButton"] button { background:linear-gradient(135deg,#087F8C,#0A9B9B)!important; color:white!important; border:0!important; border-radius:10px!important; font-weight:700!important; padding:.58rem 1rem!important; box-shadow:0 5px 13px rgba(8,127,140,.18); transition:transform .15s ease, box-shadow .15s ease; }
.stButton button:hover, .stDownloadButton button:hover, [data-testid="stFormSubmitButton"] button:hover { transform:translateY(-1px); box-shadow:0 8px 18px rgba(8,127,140,.25); }
[data-testid="stTextInput"] input, [data-testid="stNumberInput"] input, [data-testid="stSelectbox"] div[data-baseweb="select"], [data-testid="stTextArea"] textarea { border-radius:9px!important; }
[data-testid="stExpander"], [data-testid="stDataFrame"], [data-testid="stTable"] { background:white!important; border:1px solid var(--line)!important; border-radius:13px!important; overflow:hidden; }
[data-testid="stAlert"] { border-radius:12px!important; }
[data-testid="stTabs"] button { font-weight:700!important; }
[data-testid="stPlotlyChart"] { background:white; border:1px solid var(--line); border-radius:14px; padding:8px; }
hr { border-color:var(--line)!important; }
/* Login screen */
[data-testid="stForm"] { background:rgba(255,255,255,.96); border:1px solid #DCE7EE; border-radius:18px; padding:1.35rem 1.4rem; box-shadow:0 18px 50px rgba(16,38,61,.10); }
[data-testid="stForm"] [data-testid="stTextInput"] label { font-weight:700; color:#34465B!important; }
/* Compact branded header */
.pi-topline { display:flex; align-items:center; justify-content:space-between; gap:16px; padding:15px 20px; margin:0 0 22px; background:linear-gradient(110deg,#10263D,#17475A); border:1px solid #244D60; border-radius:16px; box-shadow:0 10px 25px rgba(16,38,61,.12); }
.pi-brand { display:flex; align-items:center; gap:12px; color:#F5FBFC; }
.pi-mark { width:42px; height:42px; display:grid; place-items:center; border-radius:12px; background:linear-gradient(135deg,#0A9B9B,#75D9C9); color:#10263D; font-size:22px; font-weight:900; }
.pi-brand-title { font-family:'Manrope',sans-serif; font-weight:800; font-size:1.02rem; letter-spacing:-.02em; color:#F5FBFC; }
.pi-brand-sub { font-size:.72rem; color:#B8D1D9; margin-top:2px; }
.pi-live { color:#9BE7D8; font-size:.75rem; font-weight:700; letter-spacing:.08em; text-transform:uppercase; white-space:nowrap; }
.pi-login-kicker { color:#087F8C; font-size:.73rem; font-weight:800; letter-spacing:.15em; text-transform:uppercase; text-align:center; }
.pi-login-title { color:#14243A; font-family:'Manrope',sans-serif; font-size:2rem; font-weight:800; letter-spacing:-.05em; text-align:center; margin:.35rem 0; }
.pi-login-copy { color:#66778C; text-align:center; font-size:.92rem; margin-bottom:1.5rem; }
@media(max-width:700px){ .main .block-container{padding:1rem .8rem 2rem;} .pi-topline{padding:12px;} .pi-live{display:none;} h1{font-size:1.7rem!important;} }
</style>
""", unsafe_allow_html=True)


# =====================================================
# 3. DEMO LOGIN AND ROLE-BASED ACCESS
# =====================================================

def password_hash(password):
    return hashlib.sha256(password.encode("utf-8")).hexdigest()

# Demo accounts for this prototype. For real deployment, use a
# database, salted password hashing, and proper authentication.
USERS = {
    "manager": {
        "password_hash": password_hash("Manager@123"),
        "role": "Plant Manager",
        "name": "Plant Manager"
    },
    "supervisor": {
        "password_hash": password_hash("Supervisor@123"),
        "role": "Supervisor",
        "name": "Production Supervisor"
    },
    "maintenance": {
        "password_hash": password_hash("Maintenance@123"),
        "role": "Maintenance Team",
        "name": "Maintenance Engineer"
    },
    "control": {
        "password_hash": password_hash("Control@123"),
        "role": "Control Team",
        "name": "Control Room Operator"
    }
}

ROLE_PAGES = {
    "Plant Manager": [
        "Dashboard", "Machine Monitoring", "Risk Analysis",
        "Early Warning Alerts", "Disruption Simulator", "ML Prediction",
        "Production Forecasting", "AI Intelligence Assistant",
        "Maintenance Prioritization", "Maintenance Work Orders",
        "Live Sensor Monitoring", "Incident Control Center"
    ],
    "Supervisor": [
        "Dashboard", "Machine Monitoring", "Risk Analysis",
        "Early Warning Alerts", "Disruption Simulator",
        "Production Forecasting", "AI Intelligence Assistant",
        "Live Sensor Monitoring", "Incident Control Center"
    ],
    "Maintenance Team": [
        "Dashboard", "Machine Monitoring", "Early Warning Alerts",
        "AI Intelligence Assistant", "Maintenance Prioritization",
        "Maintenance Work Orders", "Live Sensor Monitoring"
    ],
    "Control Team": [
        "Dashboard", "Machine Monitoring", "Risk Analysis",
        "Early Warning Alerts", "ML Prediction",
        "AI Intelligence Assistant", "Live Sensor Monitoring",
        "Incident Control Center"
    ]
}

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if not st.session_state.logged_in:
    st.markdown("<div style='max-width:560px;margin:3.2rem auto 1rem auto;'>", unsafe_allow_html=True)
    st.markdown("<div class='pi-login-kicker'>INDUSTRIAL OPERATIONS INTELLIGENCE</div><div class='pi-login-title'>Production, in control.</div><div class='pi-login-copy'>A unified workspace for monitoring, predicting and preventing production disruption.</div>", unsafe_allow_html=True)

    with st.container():
        st.subheader("Sign in to your workspace")
        with st.form("login_form"):
            username = st.text_input("Username", placeholder="Enter your username")
            password = st.text_input("Password", type="password", placeholder="Enter your password")
            submitted = st.form_submit_button("Login", use_container_width=True)

        if submitted:
            account = USERS.get(username.strip().lower())
            if account and account["password_hash"] == password_hash(password):
                st.session_state.logged_in = True
                st.session_state.username = username.strip().lower()
                st.session_state.user_role = account["role"]
                st.session_state.display_name = account["name"]
                st.rerun()
            else:
                st.error("Incorrect username or password. Please try again.")

    with st.expander("View demo login credentials"):
        st.markdown("""
        | Role | Username | Password |
        |---|---|---|
        | Plant Manager | `manager` | `Manager@123` |
        | Supervisor | `supervisor` | `Supervisor@123` |
        | Maintenance Team | `maintenance` | `Maintenance@123` |
        | Control Team | `control` | `Control@123` |
        """)
    st.caption("Prototype login: accounts are stored in this application code. Do not use these demo credentials for a real deployment.")
    st.markdown("</div>", unsafe_allow_html=True)
    st.stop()

CURRENT_ROLE = st.session_state.user_role
CURRENT_USER = st.session_state.display_name
ALLOWED_PAGES = ROLE_PAGES[CURRENT_ROLE]


# =====================================================
# 4. HEADER
# =====================================================

st.markdown(f"""
<div class="pi-topline">
  <div class="pi-brand">
    <div class="pi-mark">⌁</div>
    <div><div class="pi-brand-title">NEXUS · Production Intelligence</div>
    <div class="pi-brand-sub">Disruption early warning & operations workspace</div></div>
  </div>
  <div class="pi-live">● &nbsp; WORKSPACE ACTIVE</div>
</div>
""", unsafe_allow_html=True)
st.markdown(f"### {CURRENT_ROLE} workspace")
st.caption(f"Welcome, {CURRENT_USER}  ·  Monitor  /  Predict  /  Analyze  /  Prevent")
st.divider()

# =====================================================
# 4. DATASET
# =====================================================

REQUIRED_COLUMNS = [
    "Machine",
    "Production_Line",
    "Downtime_Min",
    "Defect_Rate",
    "Maintenance_Due_Days",
    "Production_Units",
    "Issue"
]

@st.cache_data
def load_default_data():
    return pd.read_csv("production_data.csv")

if CURRENT_ROLE == "Plant Manager":
    uploaded_file = st.sidebar.file_uploader(
        "Upload Production CSV",
        type=["csv"],
        help="Only Plant Managers can replace the production dataset in this prototype."
    )
else:
    uploaded_file = None
    st.sidebar.caption("Dataset upload is restricted to Plant Managers.")

if uploaded_file is not None:
    try:
        df = pd.read_csv(uploaded_file)

        missing = [
            col for col in REQUIRED_COLUMNS
            if col not in df.columns
        ]

        if missing:
            st.error(
                "Missing columns: " + ", ".join(missing)
            )
            st.stop()

    except Exception as e:
        st.error(f"CSV loading error: {e}")
        st.stop()
else:
    df = load_default_data()

# Validate numeric values
NUMERIC_COLUMNS = [
    "Downtime_Min",
    "Defect_Rate",
    "Maintenance_Due_Days",
    "Production_Units"
]

try:
    for col in NUMERIC_COLUMNS:
        df[col] = pd.to_numeric(df[col], errors="raise")

    if df.empty:
        st.error("The uploaded CSV contains no records.")
        st.stop()

    if df[NUMERIC_COLUMNS].isna().any().any():
        st.error("Numeric columns contain missing values.")
        st.stop()

    if (df[NUMERIC_COLUMNS] < 0).any().any():
        st.error("Numeric production values cannot be negative.")
        st.stop()

except Exception as e:
    st.error(f"Invalid production data: {e}")
    st.stop()

# =====================================================
# 5. RULE-BASED RISK ENGINE
# =====================================================

def calculate_risk(row):

    score = 0

    if row["Downtime_Min"] > 60:
        score += 35
    elif row["Downtime_Min"] > 30:
        score += 20

    if row["Defect_Rate"] > 5:
        score += 30
    elif row["Defect_Rate"] > 3:
        score += 15

    if row["Maintenance_Due_Days"] <= 3:
        score += 25
    elif row["Maintenance_Due_Days"] <= 7:
        score += 15

    if row["Production_Units"] < 600:
        score += 10

    return min(score, 100)

def risk_level(score):

    if score >= 60:
        return "High"
    elif score >= 30:
        return "Medium"
    return "Low"

def root_cause(row):

    causes = []

    if row["Downtime_Min"] > 60:
        causes.append("Excessive machine downtime")
    elif row["Downtime_Min"] > 30:
        causes.append("Moderate machine downtime")

    if row["Defect_Rate"] > 5:
        causes.append("High product defect rate")
    elif row["Defect_Rate"] > 3:
        causes.append("Quality variation")

    if row["Maintenance_Due_Days"] <= 3:
        causes.append("Maintenance approaching")

    if row["Production_Units"] < 600:
        causes.append("Low production output")

    return (
        "; ".join(causes)
        if causes
        else "No major operational risk indicators detected"
    )

def recommendation(row):

    actions = []

    if row["Downtime_Min"] > 60:
        actions.append("Inspect machine and investigate downtime")

    if row["Defect_Rate"] > 5:
        actions.append("Investigate quality control")

    if row["Maintenance_Due_Days"] <= 3:
        actions.append("Schedule preventive maintenance")

    if row["Production_Units"] < 600:
        actions.append("Review production capacity")

    return (
        " | ".join(actions)
        if actions
        else "Continue routine monitoring"
    )

df["Risk_Score"] = df.apply(calculate_risk, axis=1)
df["Risk_Level"] = df["Risk_Score"].apply(risk_level)
df["Root_Cause"] = df.apply(root_cause, axis=1)
df["Recommended_Action"] = df.apply(recommendation, axis=1)

# =====================================================
# 6. MACHINE LEARNING TRAINING DATA
# =====================================================

@st.cache_resource
def train_models():

    rng = np.random.default_rng(42)

    n = 4000

    training = pd.DataFrame({
        "Downtime_Min": rng.integers(0, 181, n),
        "Defect_Rate": rng.uniform(0, 15, n),
        "Maintenance_Due_Days": rng.integers(0, 31, n),
        "Production_Units": rng.integers(200, 1201, n)
    })

    # Generate demonstration labels using
    # predefined synthetic manufacturing rules.

    training["Risk_Score"] = training.apply(
        calculate_risk, axis=1
    )

    training["Disruption"] = (
        training["Risk_Score"] >= 60
    ).astype(int)

    features = [
        "Downtime_Min",
        "Defect_Rate",
        "Maintenance_Due_Days",
        "Production_Units"
    ]

    classifier = RandomForestClassifier(
        n_estimators=100,
        max_depth=8,
        random_state=42,
        class_weight="balanced"
    )

    classifier.fit(
        training[features],
        training["Disruption"]
    )

    # Synthetic production forecasting model

    forecast_data = training.copy()

    noise = rng.normal(0, 45, n)

    forecast_data["Expected_Production"] = (
        1100
        - 2.8 * forecast_data["Downtime_Min"]
        - 24 * forecast_data["Defect_Rate"]
        + 5 * forecast_data["Maintenance_Due_Days"]
        + noise
    ).clip(100, 1200)

    regressor = RandomForestRegressor(
        n_estimators=100,
        max_depth=10,
        random_state=42
    )

    regressor.fit(
        forecast_data[features],
        forecast_data["Expected_Production"]
    )

    return classifier, regressor, features

classifier, regressor, FEATURES = train_models()

# =====================================================
# 7. MACHINE LEARNING PREDICTION
# =====================================================

def ml_prediction(row):

    sample = pd.DataFrame([{
        "Downtime_Min": row["Downtime_Min"],
        "Defect_Rate": row["Defect_Rate"],
        "Maintenance_Due_Days": row["Maintenance_Due_Days"],
        "Production_Units": row["Production_Units"]
    }])

    probability = classifier.predict_proba(sample)[0][1]

    prediction = classifier.predict(sample)[0]

    return (
        "High" if prediction == 1 else "Low",
        round(probability * 100, 2)
    )

df["ML_Prediction"] = df.apply(
    lambda row: ml_prediction(row)[0], axis=1
)

df["Disruption_Probability"] = df.apply(
    lambda row: ml_prediction(row)[1], axis=1
)

# =====================================================
# 8. NAVIGATION
# =====================================================

st.sidebar.title("🏭 Workspace")
st.sidebar.write(f"**{CURRENT_USER}**")
st.sidebar.caption(CURRENT_ROLE)

page = st.sidebar.radio(
    "Select Module",
    ALLOWED_PAGES
)

st.sidebar.divider()
st.sidebar.info("Production Intelligence System\\n\\nRole-based prototype | Version 4.0")

if st.sidebar.button("Log out", use_container_width=True):
    for key in ["logged_in", "username", "user_role", "display_name"]:
        st.session_state.pop(key, None)
    st.rerun()

# =====================================================
# 9. DASHBOARD
# =====================================================

if page == "Dashboard":

    st.header(f"📊 {CURRENT_ROLE} Dashboard")

    role_messages = {
        "Plant Manager": "Plant-wide overview: review production performance, business risks and operational priorities.",
        "Supervisor": "Shift operations view: monitor machine output, downtime, quality and production disruptions.",
        "Maintenance Team": "Maintenance workspace: focus on equipment condition, upcoming maintenance and assigned work.",
        "Control Team": "Control room view: monitor risk signals, acknowledge alerts and coordinate incident response."
    }
    st.info(role_messages[CURRENT_ROLE])

    total = len(df)
    high = len(df[df["Risk_Level"] == "High"])
    medium = len(df[df["Risk_Level"] == "Medium"])
    low = len(df[df["Risk_Level"] == "Low"])

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Total Machines", total)
    c2.metric("High Risk", high)
    c3.metric("Medium Risk", medium)
    c4.metric("Low Risk", low)

    if CURRENT_ROLE == "Plant Manager":
        st.subheader("Management priorities")
        st.write("Review high-risk equipment, production output trends and the maintenance priority ranking.")
    elif CURRENT_ROLE == "Supervisor":
        st.subheader("Shift priorities")
        st.write(f"Machines requiring attention this shift: **{high + medium}** (high- and medium-risk combined).")
    elif CURRENT_ROLE == "Maintenance Team":
        due_soon = int((df["Maintenance_Due_Days"] <= 7).sum())
        st.subheader("Maintenance priorities")
        st.metric("Machines due for maintenance within 7 days", due_soon)
    else:
        st.subheader("Control room priorities")
        st.metric("High-risk alerts to review", high)
        st.write("Open the Incident Control Center to acknowledge and track alerts.")

    st.divider()

    left, right = st.columns(2)

    with left:

        st.subheader("Risk Distribution")

        fig = px.pie(
            df,
            names="Risk_Level",
            hole=0.45,
            color="Risk_Level",
            color_discrete_map={
                "High": "#EF4444",
                "Medium": "#F59E0B",
                "Low": "#22C55E"
            }
        )

        st.plotly_chart(fig, use_container_width=True)

    with right:

        st.subheader("Production Output")

        fig = px.bar(
            df,
            x="Machine",
            y="Production_Units",
            color="Production_Units",
            color_continuous_scale="Blues"
        )

        st.plotly_chart(fig, use_container_width=True)

    st.subheader("Machine Details")

    st.dataframe(df, use_container_width=True, hide_index=True)

    st.download_button(
        "📥 Download Production Report",
        data=df.to_csv(index=False).encode("utf-8"),
        file_name="production_report.csv",
        mime="text/csv"
    )

# =====================================================
# 10. MACHINE MONITORING
# =====================================================

elif page == "Machine Monitoring":

    st.header("⚙️ Machine Monitoring")

    selected = st.selectbox(
        "Select Machine",
        df["Machine"].tolist()
    )

    machine = df[df["Machine"] == selected].iloc[0]

    a, b, c = st.columns(3)

    a.metric("Downtime", f"{machine['Downtime_Min']} min")
    b.metric("Defect Rate", f"{machine['Defect_Rate']}%")
    c.metric("Production Units", int(machine["Production_Units"]))

    a, b = st.columns(2)

    a.metric("Risk Score", f"{machine['Risk_Score']}/100")
    b.metric("Risk Level", machine["Risk_Level"])

    st.divider()

    st.subheader("Detected Issue")
    st.write(machine["Issue"])

    st.subheader("Root Cause Analysis")
    st.warning(machine["Root_Cause"])

    st.subheader("Recommended Action")
    st.success(machine["Recommended_Action"])

    st.subheader("ML Disruption Prediction")

    st.metric(
        "Disruption Probability",
        f"{machine['Disruption_Probability']}%"
    )

    st.write(
        "Model classification:",
        machine["ML_Prediction"]
    )

# =====================================================
# 11. RISK ANALYSIS
# =====================================================

elif page == "Risk Analysis":

    st.header("📈 Production Risk Analysis")

    fig = px.bar(
        df,
        x="Machine",
        y="Risk_Score",
        color="Risk_Level",
        text="Risk_Score",
        color_discrete_map={
            "High": "#EF4444",
            "Medium": "#F59E0B",
            "Low": "#22C55E"
        }
    )

    fig.update_layout(yaxis_range=[0, 110])

    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Risk Details")

    st.dataframe(
        df[[
            "Machine",
            "Risk_Score",
            "Risk_Level",
            "Root_Cause",
            "Recommended_Action"
        ]],
        use_container_width=True,
        hide_index=True
    )

# =====================================================
# 12. EARLY WARNING ALERTS
# =====================================================

elif page == "Early Warning Alerts":

    st.header("🚨 Early Warning Center")

    risky = df[df["Risk_Level"] == "High"]

    if not risky.empty:

        st.error(
            f"{len(risky)} high-risk machine(s) detected!"
        )

        for _, row in risky.iterrows():

            with st.expander(
                f"{row['Machine']} - Risk {row['Risk_Score']}/100",
                expanded=True
            ):

                st.write("Issue:", row["Issue"])
                st.write("Root Cause:", row["Root_Cause"])
                st.write("Action:", row["Recommended_Action"])
                st.write(
                    "ML Disruption Probability:",
                    f"{row['Disruption_Probability']}%"
                )

    else:
        st.success("No high-risk machines detected.")

    st.subheader("All Machine Alerts")

    for _, row in df.iterrows():

        if row["Risk_Level"] == "High":
            st.error(f"{row['Machine']}: HIGH RISK")

        elif row["Risk_Level"] == "Medium":
            st.warning(f"{row['Machine']}: MEDIUM RISK")

        else:
            st.success(f"{row['Machine']}: LOW RISK")

# =====================================================
# 13. DISRUPTION SIMULATOR
# =====================================================

elif page == "Disruption Simulator":

    st.header("🧪 Production Disruption Simulator")

    selected = st.selectbox(
        "Choose Machine",
        df["Machine"].tolist()
    )

    machine = df[df["Machine"] == selected].iloc[0]

    c1, c2 = st.columns(2)

    with c1:

        downtime = st.slider(
            "Downtime (Minutes)",
            0, 180, int(machine["Downtime_Min"])
        )

        defects = st.slider(
            "Defect Rate (%)",
            0.0, 15.0,
            float(machine["Defect_Rate"]),
            step=0.1
        )

    with c2:

        maintenance = st.slider(
            "Days Until Maintenance",
            0, 30,
            int(machine["Maintenance_Due_Days"])
        )

        production = st.slider(
            "Production Units",
            0, 1200,
            int(machine["Production_Units"])
        )

    simulated = {
        "Downtime_Min": downtime,
        "Defect_Rate": defects,
        "Maintenance_Due_Days": maintenance,
        "Production_Units": production
    }

    score = calculate_risk(simulated)
    level = risk_level(score)

    ml_level, ml_probability = ml_prediction(simulated)

    st.divider()

    c1, c2, c3 = st.columns(3)

    c1.metric("Rule-Based Risk", f"{score}/100")
    c2.metric("Risk Classification", level)
    c3.metric("ML Disruption Probability", f"{ml_probability}%")

    if level == "High":
        st.error("Critical production disruption risk detected.")
    elif level == "Medium":
        st.warning("Moderate disruption risk detected.")
    else:
        st.success("Low disruption risk detected.")

    st.write("ML Model Prediction:", ml_level)

# =====================================================
# 14. MACHINE LEARNING PREDICTION
# =====================================================

elif page == "ML Prediction":

    st.header("🤖 Machine Learning Prediction Center")

    st.write(
        "The Random Forest model estimates the probability "
        "of a production disruption from machine conditions."
    )

    st.info(
        "Demonstration model trained on 4,000 synthetic "
        "manufacturing examples. Predictions require validation "
        "against real historical factory data."
    )

    st.subheader("Machine-wise Predictions")

    fig = px.bar(
        df,
        x="Machine",
        y="Disruption_Probability",
        color="ML_Prediction",
        text="Disruption_Probability",
        color_discrete_map={
            "High": "#EF4444",
            "Low": "#22C55E"
        },
        labels={
            "Disruption_Probability": "Predicted probability (%)"
        }
    )

    fig.update_layout(yaxis_range=[0, 105])

    st.plotly_chart(fig, use_container_width=True)

    st.dataframe(
        df[[
            "Machine",
            "ML_Prediction",
            "Disruption_Probability",
            "Risk_Level"
        ]],
        use_container_width=True,
        hide_index=True
    )

    st.caption(
        "The probability is a model estimate, not a calibrated "
        "real-world failure probability."
    )

# =====================================================
# 15. PRODUCTION FORECASTING
# =====================================================

elif page == "Production Forecasting":

    st.header("📉 Production Output Forecasting")

    st.write(
        "Estimate production output under different "
        "machine operating conditions."
    )

    selected = st.selectbox(
        "Select Machine",
        df["Machine"].tolist()
    )

    machine = df[df["Machine"] == selected].iloc[0]

    c1, c2 = st.columns(2)

    with c1:

        future_downtime = st.slider(
            "Expected Downtime",
            0, 180,
            int(machine["Downtime_Min"])
        )

        future_defect = st.slider(
            "Expected Defect Rate",
            0.0, 15.0,
            float(machine["Defect_Rate"]),
            step=0.1
        )

    with c2:

        future_maintenance = st.slider(
            "Days Until Maintenance",
            0, 30,
            int(machine["Maintenance_Due_Days"])
        )

    forecast_input = pd.DataFrame([{
        "Downtime_Min": future_downtime,
        "Defect_Rate": future_defect,
        "Maintenance_Due_Days": future_maintenance,
        "Production_Units": machine["Production_Units"]
    }])

    estimated = regressor.predict(forecast_input)[0]

    st.divider()

    st.metric(
        "Estimated Production Output",
        f"{estimated:.0f} units"
    )

    difference = estimated - machine["Production_Units"]

    st.metric(
        "Difference from Current Recorded Output",
        f"{difference:+.0f} units"
    )

    st.info(
        "This is a scenario-based estimate from a synthetic "
        "training dataset, not a validated time-series forecast."
    )

# =====================================================
# 16. AI INTELLIGENCE ASSISTANT
# =====================================================

elif page == "AI Intelligence Assistant":

    st.header("🧠 Factory Intelligence Assistant")

    st.write(
        "Ask questions about the uploaded production records."
    )

    selected = st.selectbox(
        "Choose a machine to investigate",
        df["Machine"].tolist()
    )

    machine = df[df["Machine"] == selected].iloc[0]

    question = st.text_input(
        "Ask your question",
        placeholder="Why is this machine at risk?"
    )

    if st.button("Analyze Production Data"):

        if not question.strip():

            st.warning("Please enter a question.")

        else:

            q = question.lower()

            st.subheader("Assistant Response")

            if any(word in q for word in [
                "risk", "danger", "disruption", "probability"
            ]):

                st.write(
                    f"{selected} has a rule-based risk score of "
                    f"{machine['Risk_Score']}/100."
                )

                st.write(
                    f"ML disruption probability: "
                    f"{machine['Disruption_Probability']}%."
                )

                st.write(
                    "Risk category:",
                    machine["Risk_Level"]
                )

            elif any(word in q for word in [
                "why", "cause", "reason", "problem"
            ]):

                st.write(machine["Root_Cause"])

            elif any(word in q for word in [
                "action", "solution", "recommend", "maintenance"
            ]):

                st.write(machine["Recommended_Action"])

            elif any(word in q for word in [
                "production", "output", "units"
            ]):

                st.write(
                    f"{selected} currently records "
                    f"{machine['Production_Units']} production units."
                )

            elif any(word in q for word in [
                "downtime", "stop", "stoppage"
            ]):

                st.write(
                    f"{selected} has "
                    f"{machine['Downtime_Min']} minutes of downtime."
                )

            elif any(word in q for word in [
                "defect", "quality"
            ]):

                st.write(
                    f"{selected} has a defect rate of "
                    f"{machine['Defect_Rate']}%."
                )

            else:

                st.write(
                    f"Machine: {selected}\n\n"
                    f"Issue: {machine['Issue']}\n\n"
                    f"Root Cause: {machine['Root_Cause']}\n\n"
                    f"Recommended Action: "
                    f"{machine['Recommended_Action']}"
                )

            st.caption(
                "Prototype data assistant using predefined "
                "question categories; not an external generative AI model."
            )

# =====================================================
# 17. SMART MAINTENANCE PRIORITIZATION
# =====================================================

elif page == "Maintenance Prioritization":

    st.header("🛠️ Smart Maintenance Prioritization")

    st.write(
        "Prioritize machines according to their "
        "operational risk and maintenance urgency."
    )

    priority = df.sort_values(
        by=[
            "Risk_Score",
            "Maintenance_Due_Days",
            "Downtime_Min"
        ],
        ascending=[False, True, False]
    ).reset_index(drop=True)

    priority.insert(
        0,
        "Priority_Rank",
        range(1, len(priority) + 1)
    )

    st.subheader("Maintenance Priority Ranking")

    st.dataframe(
        priority[[
            "Priority_Rank",
            "Machine",
            "Risk_Score",
            "Risk_Level",
            "Maintenance_Due_Days",
            "Recommended_Action"
        ]],
        use_container_width=True,
        hide_index=True
    )

    if not priority.empty:

        top = priority.iloc[0]

        st.error(
            f"First machine to investigate: {top['Machine']}"
        )

        st.write(
            "Reason:",
            top["Root_Cause"]
        )

        st.write(
            "Recommended Action:",
            top["Recommended_Action"]
        )

    st.caption(
        "This ranking is a prototype priority heuristic, "
        "not an optimized maintenance schedule."
    )

# =====================================================
# 18. LIVE SENSOR MONITORING
# =====================================================

elif page == "Live Sensor Monitoring":

    st.header("📡 Live Factory Sensor Monitoring")

    st.write(
        "Simulate incoming machine sensor readings "
        "and observe changing operating conditions."
    )

    st.info(
        "Demo mode: readings are randomly simulated when "
        "you press the update button. No physical IoT "
        "sensors are connected."
    )

    if "sensor_data" not in st.session_state:

        st.session_state.sensor_data = {}

        for _, row in df.iterrows():

            st.session_state.sensor_data[row["Machine"]] = {
                "temperature": round(
                    np.random.uniform(45, 80), 1
                ),
                "vibration": round(
                    np.random.uniform(1, 5), 2
                ),
                "pressure": round(
                    np.random.uniform(20, 40), 1
                )
            }

    selected = st.selectbox(
        "Select machine",
        df["Machine"].tolist()
    )

    if st.button("🔄 Update Simulated Sensor Readings"):

        st.session_state.sensor_data[selected] = {
            "temperature": round(
                np.random.uniform(45, 110), 1
            ),
            "vibration": round(
                np.random.uniform(1, 10), 2
            ),
            "pressure": round(
                np.random.uniform(20, 50), 1
            )
        }

    readings = st.session_state.sensor_data[selected]

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Temperature",
        f"{readings['temperature']} °C"
    )

    c2.metric(
        "Vibration",
        f"{readings['vibration']} mm/s"
    )

    c3.metric(
        "Pressure",
        f"{readings['pressure']} PSI"
    )

    st.divider()

    st.subheader("Sensor Health Analysis")

    alerts = []

    if readings["temperature"] > 85:
        alerts.append("High temperature detected")

    if readings["vibration"] > 6:
        alerts.append("Excessive vibration detected")

    if readings["pressure"] > 45:
        alerts.append("Abnormal pressure detected")

    if alerts:

        for alert in alerts:
            st.error("🚨 " + alert)

    else:

        st.success(
            "Sensor readings are within the demo thresholds."
        )

    st.caption(
        "These sensor values are simulated and do not represent "
        "validated equipment safety limits."
    )


# =====================================================
# 19. MAINTENANCE WORK ORDERS
# =====================================================

elif page == "Maintenance Work Orders":

    st.header("🛠️ Maintenance Work Orders")
    st.write("Track maintenance activity for machines that need attention.")

    if "maintenance_status" not in st.session_state:
        st.session_state.maintenance_status = {
            machine: "Pending" for machine in df["Machine"].tolist()
        }

    work_df = df.copy()
    work_df["Work_Order_Status"] = work_df["Machine"].map(
        st.session_state.maintenance_status
    )
    work_df = work_df.sort_values(
        ["Risk_Score", "Maintenance_Due_Days"],
        ascending=[False, True]
    )

    st.dataframe(
        work_df[[
            "Machine", "Production_Line", "Risk_Level", "Risk_Score",
            "Maintenance_Due_Days", "Recommended_Action", "Work_Order_Status"
        ]],
        use_container_width=True,
        hide_index=True
    )

    st.subheader("Update a work order")
    selected_work_machine = st.selectbox(
        "Select machine",
        df["Machine"].tolist(),
        key="maintenance_work_machine"
    )
    current_status = st.session_state.maintenance_status.get(
        selected_work_machine, "Pending"
    )
    new_status = st.selectbox(
        "Work order status",
        ["Pending", "In Progress", "Completed", "On Hold"],
        index=["Pending", "In Progress", "Completed", "On Hold"].index(current_status)
    )
    if st.button("Save maintenance status"):
        st.session_state.maintenance_status[selected_work_machine] = new_status
        st.success(f"{selected_work_machine} work order updated to: {new_status}")
        st.rerun()

    st.caption("Work-order status is stored in this browser session only; it is not yet saved to a permanent database.")


# =====================================================
# 20. INCIDENT CONTROL CENTER
# =====================================================

elif page == "Incident Control Center":

    st.header("🚨 Incident Control Center")
    st.write("Review machine risk alerts, acknowledge incidents and track response status.")

    if "incident_status" not in st.session_state:
        st.session_state.incident_status = {
            machine: "New" for machine in df["Machine"].tolist()
        }

    incident_df = df[df["Risk_Level"].isin(["High", "Medium"])].copy()
    if incident_df.empty:
        st.success("No medium- or high-risk incidents are currently listed.")
    else:
        incident_df["Incident_Status"] = incident_df["Machine"].map(
            st.session_state.incident_status
        )
        st.dataframe(
            incident_df[[
                "Machine", "Production_Line", "Risk_Level", "Risk_Score",
                "Issue", "Root_Cause", "Incident_Status"
            ]],
            use_container_width=True,
            hide_index=True
        )

        st.subheader("Update incident response")
        incident_machine = st.selectbox(
            "Select machine incident",
            incident_df["Machine"].tolist(),
            key="incident_machine"
        )
        current_incident = st.session_state.incident_status.get(
            incident_machine, "New"
        )
        incident_options = ["New", "Acknowledged", "Assigned", "Escalated", "Resolved"]
        incident_new_status = st.selectbox(
            "Incident status",
            incident_options,
            index=incident_options.index(current_incident)
        )
        if st.button("Update incident status"):
            st.session_state.incident_status[incident_machine] = incident_new_status
            st.success(f"{incident_machine} incident marked as {incident_new_status}.")
            st.rerun()

    st.caption("Incident updates are session-based in this prototype. Persistent multi-user tracking requires a shared database.")


# =====================================================
# 21. FOOTER
# =====================================================

st.divider()

st.caption(
    "AI-Enabled Production Disruption Early Warning System | "
    "Version 4.0"
)

st.caption(
    "Prototype using synthetic training and demonstration data. "
    "Validate all models against real factory data before operational use."
)