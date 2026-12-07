import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# =========================================================
# FINOVA AI | EMERALD LUXE
# Financial Intelligence & Fraud Analytics Platform
# =========================================================

st.set_page_config(
    page_title="FINOVA AI | Financial Intelligence",
    page_icon="◆",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- DATA ----------------

TOTAL = 6362620
NORMAL = 6354407
FRAUD = 8213
FRAUD_RATE = FRAUD / TOTAL * 100

type_data = pd.DataFrame({
    "Transaction Type": ["CASH_OUT", "TRANSFER", "PAYMENT", "CASH_IN", "DEBIT"],
    "Normal": [2233384, 528812, 2151495, 1399284, 41432],
    "Fraud": [4116, 4097, 0, 0, 0]
})

type_data["Total"] = type_data["Normal"] + type_data["Fraud"]
type_data["Fraud Rate"] = type_data["Fraud"] / type_data["Total"] * 100

MODEL_METRICS = {
    "Accuracy": "99.87%",
    "Precision": "95.31%",
    "Recall": "94.10%",
    "F1 Score": "94.70%"
}

features = pd.DataFrame({
    "Feature": [
        "oldbalanceOrg", "newbalanceOrig", "amount",
        "type_TRANSFER", "type_PAYMENT", "newbalanceDest",
        "step", "oldbalanceDest", "type_CASH_IN",
        "type_CASH_OUT", "type_DEBIT"
    ],
    "Importance": [
        0.323701, 0.162897, 0.154894,
        0.072954, 0.061811, 0.056613,
        0.053196, 0.041750, 0.038238,
        0.033591, 0.000355
    ]
})

# ---------------- THEME ----------------

BG = "#07110F"
PANEL = "#0D1C18"
PANEL2 = "#122720"
LINE = "#244438"
TEXT = "#F1F5F0"
MUTED = "#9AAFA4"
EMERALD = "#42D6A0"
GOLD = "#D8B56D"
RED = "#FF727C"
TEAL = "#65C9B5"

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Space+Grotesk:wght@400;500;600;700&display=swap');

:root {
    --bg: #07110F;
    --panel: #0D1C18;
    --panel2: #122720;
    --line: #244438;
    --text: #F1F5F0;
    --muted: #9AAFA4;
    --emerald: #42D6A0;
    --gold: #D8B56D;
    --red: #FF727C;
}

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

.stApp {
    background:
        radial-gradient(ellipse at 85% 0%, rgba(42,155,111,.16), transparent 35%),
        radial-gradient(ellipse at 5% 40%, rgba(216,181,109,.07), transparent 32%),
        #07110F;
    color: #F1F5F0;
}

[data-testid="stHeader"] {
    background: rgba(7,17,15,.95);
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0C1C17 0%, #08130F 100%);
    border-right: 1px solid #244438;
}

[data-testid="stSidebar"] * {
    color: #E8F2EC;
}

.block-container {
    max-width: 1550px;
    padding-top: 4rem;
    padding-bottom: 3rem;
}

h1, h2, h3 {
    font-family: 'Space Grotesk', sans-serif !important;
    color: #F1F5F0 !important;
}

p, label {
    color: #9AAFA4;
}

[data-testid="stRadio"] label {
    font-weight: 600 !important;
}

[data-testid="stRadio"] label:hover {
    color: #42D6A0 !important;
}

[data-testid="stMetric"] {
    background: #0D1C18;
    border: 1px solid #244438;
    border-radius: 15px;
    padding: 16px;
}

[data-testid="stMetricLabel"] {
    color: #9AAFA4 !important;
}

[data-testid="stMetricValue"] {
    color: #F1F5F0 !important;
}

[data-testid="stDataFrame"] {
    border: 1px solid #244438;
    border-radius: 14px;
}

[data-testid="stSelectbox"] label {
    color: #D8B56D !important;
    font-weight: 700 !important;
}

.stSelectbox [data-baseweb="select"] > div {
    background: #122720;
    border-color: #315B48;
    color: white;
}

.stButton button {
    background: #153B2D;
    color: #42D6A0;
    border: 1px solid #34765A;
    border-radius: 10px;
}

hr {
    border-color: #244438;
}

.eyebrow {
    color: #D8B56D;
    font-size: 10px;
    font-weight: 800;
    letter-spacing: 3px;
    text-transform: uppercase;
}

.hero {
    background:
        radial-gradient(circle at 85% 20%, rgba(66,214,160,.15), transparent 30%),
        linear-gradient(120deg, #10271E, #0D211A 55%, #172B20);
    border: 1px solid #315B48;
    border-radius: 22px;
    padding: 38px 42px;
    margin: 18px 0 28px 0;
    position: relative;
    overflow: hidden;
}

.hero:after {
    content: "◆";
    position: absolute;
    right: 55px;
    top: 0px;
    font-size: 170px;
    color: rgba(216,181,109,.08);
}

.hero h1 {
    font-size: 39px;
    font-weight: 800;
    margin: 13px 0 9px 0;
    letter-spacing: -1.5px;
    color: #FFFFFF !important;
}

.hero p {
    color: #B9CBBF;
    font-size: 14px;
    max-width: 720px;
    line-height: 1.8;
}

.hero-tags {
    margin-top: 23px;
    color: #D8B56D;
    font-size: 10px;
    letter-spacing: 2px;
    font-weight: 800;
}

.topline {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 12px;
    flex-wrap: wrap;
}

.status-pill {
    display: inline-block;
    background: rgba(66,214,160,.10);
    border: 1px solid rgba(66,214,160,.35);
    color: #68E5B5;
    padding: 7px 13px;
    border-radius: 30px;
    font-size: 10px;
    font-weight: 800;
    letter-spacing: 1px;
}

.metric-card {
    background: linear-gradient(145deg, #142B22, #0D1C18);
    border: 1px solid #315342;
    border-radius: 17px;
    padding: 21px;
    min-height: 145px;
    box-shadow: 0 9px 28px rgba(0,0,0,.18);
    transition: .2s ease;
}

.metric-card:hover {
    border-color: #D8B56D;
    transform: translateY(-3px);
}

.metric-label {
    color: #A5B9AD;
    font-size: 10px;
    letter-spacing: 1.5px;
    font-weight: 800;
}

.metric-value {
    color: #FFFFFF;
    font-family: 'Space Grotesk', sans-serif;
    font-size: 29px;
    font-weight: 700;
    margin-top: 17px;
    white-space: nowrap;
}

.metric-note {
    color: #D8B56D;
    font-size: 11px;
    margin-top: 8px;
}

.section-kicker {
    color: #D8B56D;
    letter-spacing: 2px;
    font-size: 10px;
    font-weight: 800;
    margin-top: 32px;
}

.section-heading {
    color: #F1F5F0;
    font-size: 23px;
    font-weight: 700;
    font-family: 'Space Grotesk', sans-serif;
    margin: 5px 0;
}

.section-sub {
    color: #9AAFA4;
    font-size: 12px;
    margin-bottom: 19px;
}

.insight-card {
    background: linear-gradient(120deg, #10251D, #0D1C18);
    border: 1px solid #294B39;
    border-left: 3px solid #D8B56D;
    border-radius: 12px;
    padding: 18px;
    margin: 9px 0;
    color: #DCE9E0;
    font-size: 13px;
    line-height: 1.75;
}

.insight-card b {
    color: #D8B56D;
}

.sidebar-brand {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 27px;
    font-weight: 800;
    color: #FFFFFF;
    letter-spacing: -1px;
}

.sidebar-brand span {
    color: #42D6A0;
}

.sidebar-sub {
    color: #D8B56D;
    font-size: 9px;
    letter-spacing: 2.5px;
    margin-top: 5px;
}

.sidebar-label {
    color: #D8B56D;
    font-size: 10px;
    font-weight: 800;
    letter-spacing: 2px;
}

.footer {
    border-top: 1px solid #244438;
    margin-top: 45px;
    padding-top: 20px;
    color: #7F998B;
    font-size: 10px;
    text-align: center;
    letter-spacing: 1px;
    line-height: 2;
}

div[data-testid="stVerticalBlockBorderWrapper"] {
    background: rgba(13,28,24,.65);
    border-color: #244438;
    border-radius: 16px;
}

</style>
""", unsafe_allow_html=True)


# ---------------- HELPERS ----------------

def section(title, subtitle, kicker="FINOVA INTELLIGENCE"):
    st.markdown(
        f"""
        <div class="section-kicker">{kicker}</div>
        <div class="section-heading">{title}</div>
        <div class="section-sub">{subtitle}</div>
        """,
        unsafe_allow_html=True
    )


def metric_card(label, value, note):
    st.markdown(
        f"""
        <div class="metric-card">
            <div class="metric-label">{label}</div>
            <div class="metric-value">{value}</div>
            <div class="metric-note">{note}</div>
        </div>
        """,
        unsafe_allow_html=True
    )


def chart_style(ax):
    ax.set_facecolor(PANEL)
    ax.tick_params(colors="#B9CBBF", labelsize=9)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color(LINE)
    ax.spines["bottom"].set_color(LINE)
    ax.grid(axis="y", color=LINE, alpha=.55)
    ax.set_axisbelow(True)


def make_chart_background(fig):
    fig.patch.set_facecolor(PANEL)


# ---------------- SIDEBAR ----------------

with st.sidebar:
    st.markdown(
        """
        <div class="sidebar-brand">◆ FINOVA <span>AI</span></div>
        <div class="sidebar-sub">FINANCIAL INTELLIGENCE</div>
        """,
        unsafe_allow_html=True
    )

    st.write("")
    st.divider()
    st.markdown('<div class="sidebar-label">MAIN WORKSPACE</div>', unsafe_allow_html=True)
    st.write("")

    page = st.radio(
        "Navigate",
        [
            "Executive Overview",
            "Fraud Analytics",
            "Model Intelligence",
            "Project Profile"
        ],
        label_visibility="collapsed"
    )

    st.divider()
    st.markdown('<div class="sidebar-label">DATA ENVIRONMENT</div>', unsafe_allow_html=True)
    st.write("PaySim Synthetic Dataset")
    st.caption("6.36 million transaction records")

    st.divider()
    st.markdown('<div class="sidebar-label">TECHNOLOGY STACK</div>', unsafe_allow_html=True)
    st.caption("Python · Pandas · NumPy")
    st.caption("SQL Server · Scikit-learn")
    st.caption("Streamlit · Matplotlib")

    st.divider()
    st.markdown(
        '<span class="status-pill">● SYSTEM ACTIVE</span>',
        unsafe_allow_html=True
    )

    st.write("")
    st.caption("FINOVA AI  |  PORTFOLIO PROJECT")


# ---------------- MAIN HEADER ----------------

st.markdown(
    """
    <div class="topline">
        <div class="eyebrow">FINANCIAL SECURITY / INTELLIGENCE / ANALYTICS</div>
        <div class="status-pill">● ANALYTICS ONLINE</div>
    </div>
    <div class="hero">
        <div class="eyebrow">FINANCIAL INTELLIGENCE PLATFORM</div>
        <h1>Fraud Intelligence Center</h1>
        <p>
        An end-to-end financial analytics workspace designed to explore
        transaction behaviour, identify suspicious patterns and evaluate
        machine learning performance across millions of synthetic records.
        </p>
        <div class="hero-tags">
        PYTHON &nbsp; / &nbsp; SQL SERVER &nbsp; / &nbsp;
        MACHINE LEARNING &nbsp; / &nbsp; DATA ANALYTICS
        </div>
    </div>
    """,
    unsafe_allow_html=True
)


# =========================================================
# EXECUTIVE OVERVIEW
# =========================================================

if page == "Executive Overview":

    section(
        "Executive Overview",
        "A complete snapshot of transaction activity and fraud distribution."
    )

    cols = st.columns(4, gap="medium")
    cards = [
        ("TOTAL TRANSACTIONS", f"{TOTAL:,}", "Full dataset volume"),
        ("FRAUD TRANSACTIONS", f"{FRAUD:,}", "Labelled fraud records"),
        ("NORMAL TRANSACTIONS", f"{NORMAL:,}", "Legitimate records"),
        ("OVERALL FRAUD RATE", f"{FRAUD_RATE:.3f}%", "Original dataset")
    ]

    for col, card in zip(cols, cards):
        with col:
            metric_card(*card)

    section(
        "Transaction Intelligence",
        "A visual breakdown of normal and fraudulent transaction activity."
    )

    left, right = st.columns([1.25, 1], gap="large")

    with left:
        with st.container(border=True):
            st.markdown("**Transaction Volume**")
            fig, ax = plt.subplots(figsize=(7, 3.7))
            make_chart_background(fig)

            bars = ax.barh(
                ["Normal", "Fraud"],
                [NORMAL, FRAUD],
                color=[EMERALD, RED],
                height=.48
            )
            chart_style(ax)
            ax.set_xlabel("Number of transactions", color=MUTED)

            for bar, val in zip(bars, [NORMAL, FRAUD]):
                ax.text(
                    bar.get_width(),
                    bar.get_y() + bar.get_height()/2,
                    f"  {val:,}",
                    color="white",
                    va="center",
                    fontsize=9
                )

            st.pyplot(fig, width="stretch")
            plt.close(fig)

    with right:
        with st.container(border=True):
            st.markdown("**Dataset Composition**")
            fig, ax = plt.subplots(figsize=(5, 3.7))
            make_chart_background(fig)

            ax.pie(
                [NORMAL, FRAUD],
                colors=[EMERALD, RED],
                startangle=90,
                counterclock=False,
                wedgeprops={
                    "width": .34,
                    "edgecolor": PANEL,
                    "linewidth": 3
                }
            )

            ax.text(
                0, 0,
                f"{FRAUD_RATE:.3f}%\nFRAUD",
                ha="center",
                va="center",
                color="white",
                fontsize=15,
                fontweight="bold"
            )

            st.pyplot(fig, width="stretch")
            plt.close(fig)

    section(
        "Key Intelligence Findings",
        "Important patterns identified during exploratory data analysis."
    )

    a, b, c = st.columns(3)

    findings = [
        ("01 / HIGHEST FRAUD COUNT",
         "CASH_OUT contains 4,116 labelled fraud transactions, the highest count among transaction types."),
        ("02 / HIGHEST FRAUD RATE",
         "TRANSFER has a 0.769% fraud rate, higher than other transaction categories."),
        ("03 / CLASS IMBALANCE",
         "Fraud represents only 0.129% of the original dataset, making detection challenging.")
    ]

    for col, (heading, body) in zip([a, b, c], findings):
        with col:
            st.markdown(
                f"""
                <div class="insight-card">
                <b>{heading}</b><br>{body}
                </div>
                """,
                unsafe_allow_html=True
            )


# =========================================================
# FRAUD ANALYTICS
# =========================================================

elif page == "Fraud Analytics":

    section(
        "Fraud Analytics",
        "Explore fraud counts, category-level risk and transaction patterns."
    )

    cols = st.columns(3)
    with cols[0]:
        metric_card("TOTAL FRAUD CASES", f"{FRAUD:,}", "All labelled fraud records")
    with cols[1]:
        metric_card("CASH_OUT FRAUD", "4,116", "Highest fraud count")
    with cols[2]:
        metric_card("TRANSFER FRAUD RATE", "0.769%", "Highest category rate")

    section(
        "Transaction Type Analysis",
        "Choose a metric to compare transaction categories."
    )

    selected = st.selectbox(
        "Select analysis",
        ["Fraud Count", "Fraud Rate", "Transaction Volume"]
    )

    if selected == "Fraud Count":
        values = type_data["Fraud"]
        ylabel = "Fraud transactions"
        title = "Fraud Count by Transaction Type"
        colors = [EMERALD, GOLD, "#38594A", "#38594A", "#38594A"]

    elif selected == "Fraud Rate":
        values = type_data["Fraud Rate"]
        ylabel = "Fraud rate (%)"
        title = "Fraud Rate by Transaction Type"
        colors = [EMERALD, GOLD, "#38594A", "#38594A", "#38594A"]

    else:
        values = type_data["Total"]
        ylabel = "Total transactions"
        title = "Transaction Volume by Type"
        colors = [EMERALD, GOLD, TEAL, "#658D77", "#A18A5D"]

    fig, ax = plt.subplots(figsize=(10, 4.2))
    make_chart_background(fig)

    bars = ax.bar(
        type_data["Transaction Type"],
        values,
        color=colors,
        width=.58
    )

    chart_style(ax)
    ax.set_ylabel(ylabel, color=MUTED)
    ax.set_title(title, color="white", fontsize=13, pad=18)

    for bar, val in zip(bars, values):
        if val > 0:
            label = f"{val:.3f}%" if selected == "Fraud Rate" else f"{val:,.0f}"
            ax.text(
                bar.get_x() + bar.get_width()/2,
                bar.get_height(),
                label,
                ha="center",
                va="bottom",
                color="white",
                fontsize=9
            )

    st.pyplot(fig, width="stretch")
    plt.close(fig)

    section(
        "Detailed Transaction Statistics",
        "Normal records, fraud records and fraud percentage by category."
    )

    display = type_data.copy()
    display["Fraud Rate"] = display["Fraud Rate"].map(lambda x: f"{x:.3f}%")

    st.dataframe(display, hide_index=True, width="stretch")

    st.markdown(
        """
        <div class="insight-card">
        <b>ANALYTICAL NOTE</b><br>
        CASH_OUT has the highest fraud count, while TRANSFER has the highest
        fraud rate. These are two different measures and should not be confused.
        </div>
        """,
        unsafe_allow_html=True
    )


# =========================================================
# MODEL INTELLIGENCE
# =========================================================

elif page == "Model Intelligence":

    section(
        "Model Intelligence",
        "Machine learning evaluation, classification results and feature importance."
    )

    st.markdown(
        """
        <div class="insight-card">
        <b>MODEL:</b> Random Forest Classifier &nbsp; | &nbsp;
        <b>ESTIMATORS:</b> 100 &nbsp; | &nbsp;
        <b>CLASS WEIGHT:</b> Balanced
        </div>
        """,
        unsafe_allow_html=True
    )

    cols = st.columns(4)
    for col, (name, value) in zip(cols, MODEL_METRICS.items()):
        with col:
            metric_card(name.upper(), value, "Sampled test dataset")

    section(
        "Confusion Matrix",
        "Actual versus predicted classes on the sampled test set."
    )

    matrix_values = np.array([[127012, 76], [97, 1546]])

    fig, ax = plt.subplots(figsize=(7, 3.8))
    make_chart_background(fig)

    image = ax.imshow(matrix_values, cmap="YlGn", aspect="auto")
    ax.set_xticks([0, 1], labels=["Predicted Normal", "Predicted Fraud"])
    ax.set_yticks([0, 1], labels=["Actual Normal", "Actual Fraud"])
    ax.tick_params(colors="white", labelsize=9)

    for i in range(2):
        for j in range(2):
            ax.text(
                j, i, f"{matrix_values[i, j]:,}",
                ha="center", va="center",
                color="#07110F", fontsize=13, fontweight="bold"
            )

    for spine in ax.spines.values():
        spine.set_color(LINE)

    st.pyplot(fig, width="stretch")
    plt.close(fig)

    matrix = pd.DataFrame(
        matrix_values,
        index=["Actual Normal", "Actual Fraud"],
        columns=["Predicted Normal", "Predicted Fraud"]
    )
    st.dataframe(matrix, width="stretch")

    st.markdown(
        """
        <div class="insight-card">
        <b>IMPORTANT EVALUATION CONTEXT</b><br>
        The test dataset was created after retaining all fraud records and
        approximately 10% of normal records. These metrics do not represent
        model performance at the original fraud prevalence.
        </div>
        """,
        unsafe_allow_html=True
    )

    section(
        "Feature Importance",
        "Features with the greatest contribution to model predictions."
    )

    sorted_features = features.sort_values("Importance")

    fig, ax = plt.subplots(figsize=(10, 5))
    make_chart_background(fig)

    bars = ax.barh(
        sorted_features["Feature"],
        sorted_features["Importance"],
        color=EMERALD,
        height=.62
    )

    chart_style(ax)
    ax.set_xlabel("Importance score", color=MUTED)
    ax.tick_params(axis="y", labelsize=9)

    st.pyplot(fig, width="stretch")
    plt.close(fig)


# =========================================================
# PROJECT PROFILE
# =========================================================

elif page == "Project Profile":

    section(
        "Project Profile",
        "The engineering journey, tools and architecture behind FINOVA AI."
    )

    st.markdown(
        """
        <div class="hero">
            <div class="eyebrow">PROJECT OVERVIEW</div>
            <h1>FINOVA AI</h1>
            <p>
            Financial Intelligence & Fraud Analytics Platform.
            An end-to-end portfolio project focused on understanding
            financial transaction patterns and exploring machine learning
            for fraud detection.
            </p>
            <div class="hero-tags">
            DATA ENGINEERING / ANALYTICS / MACHINE LEARNING
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    section(
        "Technology Stack",
        "Core technologies used throughout the project."
    )

    technology = [
        ("PYTHON", "Data processing and analysis"),
        ("SQL SERVER", "Structured querying and analytics"),
        ("PANDAS", "Data manipulation and exploration"),
        ("SCIKIT-LEARN", "Random Forest model training")
    ]

    tech_cols = st.columns(4)
    for col, (name, desc) in zip(tech_cols, technology):
        with col:
            st.markdown(
                f"""
                <div class="metric-card">
                    <div class="metric-label">TECHNOLOGY</div>
                    <div style="color:#42D6A0;font-size:18px;
                    font-weight:800;margin-top:14px;">{name}</div>
                    <div style="color:#9AAFA4;font-size:12px;
                    margin-top:8px;">{desc}</div>
                </div>
                """,
                unsafe_allow_html=True
            )

    section(
        "Project Workflow",
        "The major stages completed during development."
    )

    stages = [
        ("01", "Data Understanding", "Dataset inspection and quality analysis"),
        ("02", "Exploratory Analysis", "Fraud patterns, amounts and transaction behaviour"),
        ("03", "SQL Analytics", "Fraud analysis using SQL Server"),
        ("04", "Feature Engineering", "Preparing model features"),
        ("05", "Model Development", "Random Forest training and evaluation"),
        ("06", "Dashboard Development", "Interactive fraud intelligence interface")
    ]

    for number, title, description in stages:
        st.markdown(
            f"""
            <div class="insight-card">
                <b>{number} / {title}</b><br>
                {description}
            </div>
            """,
            unsafe_allow_html=True
        )

    st.warning(
        "FINOVA AI uses synthetic PaySim transaction data. "
        "It is an educational portfolio project, not a production "
        "banking fraud detection system."
    )


# ---------------- FOOTER ----------------

st.markdown(
    """
    <div class="footer">
    ◆ FINOVA AI | FINANCIAL INTELLIGENCE PLATFORM<br>
    PYTHON · SQL SERVER · MACHINE LEARNING · DATA ANALYTICS<br>
    BUILT FOR FINANCIAL DATA EXPLORATION
    </div>
    """,
    unsafe_allow_html=True
)


st.markdown("""
<a href="https://alumni.saylaniit.com/launchpad"
   target="_blank" rel="noopener"
   style="
      position: fixed;
      bottom: 15px;
      right: 15px;
      z-index: 999999;
      display: block;
      background: #ffffff;
      padding: 3px;
      border-radius: 10px;
      box-shadow: 0 4px 18px rgba(0,0,0,0.35);
   ">
   <img src="https://alumni.saylaniit.com/assets/badge-featured.svg"
        alt="Live on Alumni Link Launchpad by Saylani IT"
        width="190" />
</a>
""", unsafe_allow_html=True)

