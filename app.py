import streamlit as st
import pandas as pd
import joblib

st.set_page_config(
    page_title="AI Cybersecurity Threat Detection",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =========================
# Custom CSS
# =========================
st.markdown("""
<style>
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}

    .stApp {
        background:
            radial-gradient(circle at top right, rgba(0, 255, 200, 0.08), transparent 25%),
            radial-gradient(circle at top left, rgba(0, 140, 255, 0.08), transparent 25%),
            linear-gradient(135deg, #020617 0%, #06111f 45%, #071827 100%);
        color: #e8f1ff;
    }

    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
        max-width: 1450px;
    }

    .main-title {
        font-size: 3rem;
        font-weight: 800;
        color: #f8fbff;
        margin-bottom: 0.2rem;
        letter-spacing: -0.02em;
    }

    .sub-text {
        color: #9fb2cc;
        font-size: 1.05rem;
        margin-bottom: 1.2rem;
    }

    .glass-card {
        background: rgba(8, 18, 35, 0.78);
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-radius: 20px;
        padding: 20px;
        box-shadow: 0 10px 35px rgba(0,0,0,0.28);
        margin-bottom: 16px;
        backdrop-filter: blur(8px);
    }

    .metric-card {
        background: linear-gradient(180deg, rgba(10, 24, 46, 0.95), rgba(8, 18, 35, 0.95));
        border: 1px solid rgba(64, 211, 255, 0.16);
        border-radius: 20px;
        padding: 18px;
        min-height: 120px;
        box-shadow: 0 8px 24px rgba(0,0,0,0.25);
    }

    .metric-label {
        color: #8ea4c4;
        font-size: 0.92rem;
        margin-bottom: 6px;
    }

    .metric-value {
        color: #ffffff;
        font-size: 2rem;
        font-weight: 800;
        line-height: 1.1;
    }

    .metric-sub {
        color: #67f0c8;
        font-size: 0.85rem;
        margin-top: 8px;
    }

    .pill {
        display: inline-block;
        padding: 7px 14px;
        margin-right: 8px;
        margin-top: 6px;
        border-radius: 999px;
        background: rgba(255,255,255,0.06);
        border: 1px solid rgba(255,255,255,0.08);
        color: #d7e6fa;
        font-size: 0.84rem;
    }

    .section-title {
        font-size: 1.35rem;
        font-weight: 700;
        color: #f5fbff;
        margin-bottom: 0.8rem;
    }

    .small-title {
        color: #8af5da;
        font-size: 0.82rem;
        font-weight: 700;
        letter-spacing: 0.08em;
        text-transform: uppercase;
        margin-bottom: 0.5rem;
    }

    .banner {
        background: linear-gradient(90deg, rgba(125, 185, 36, 0.28), rgba(62, 128, 35, 0.18));
        border: 1px solid rgba(196, 255, 123, 0.18);
        color: #ebffd5;
        padding: 14px 16px;
        border-radius: 14px;
        font-weight: 600;
        margin-bottom: 16px;
    }

    .stButton > button {
        width: 100%;
        background: linear-gradient(90deg, #11d3ff 0%, #22eea1 100%);
        color: #04111f;
        font-weight: 800;
        border: none;
        border-radius: 14px;
        padding: 0.9rem 1rem;
        box-shadow: 0 8px 22px rgba(34, 238, 161, 0.22);
    }

    .stButton > button:hover {
        color: #04111f;
        border: none;
        opacity: 0.95;
    }

    div[data-testid="stFileUploader"] {
        background: rgba(255,255,255,0.03);
        border-radius: 14px;
        padding: 8px;
    }

    [data-testid="stDataFrame"] {
        border-radius: 16px;
        overflow: hidden;
        border: 1px solid rgba(255,255,255,0.06);
    }

    section[data-testid="stSidebar"] {
        background: rgba(4, 12, 24, 0.95);
        border-right: 1px solid rgba(255,255,255,0.06);
    }

    .sidebar-box {
        background: rgba(255,255,255,0.03);
        border: 1px solid rgba(255,255,255,0.07);
        border-radius: 16px;
        padding: 14px;
        margin-bottom: 14px;
        color: #b7c8e3;
        font-size: 0.92rem;
    }

    .tab-note {
        color: #9cb0ce;
        margin-bottom: 10px;
    }
</style>
""", unsafe_allow_html=True)

# =========================
# Load model
# =========================
@st.cache_resource
def load_model():
    model = joblib.load("models/extratrees_model.pkl")
    feature_cols = joblib.load("models/feature_columns.pkl")
    return model, feature_cols

model, feature_cols = load_model()

# =========================
# Sidebar
# =========================
with st.sidebar:
    st.markdown("## Mission Control")
    st.markdown(
        '<div class="sidebar-box">This dashboard scores network traffic and highlights suspicious flows with confidence scores, severity levels, and alert summaries.</div>',
        unsafe_allow_html=True
    )

    st.markdown("### Scan Flow")
    st.markdown(
        '<div class="sidebar-box">1. Upload CSV<br>2. Run Threat Scan<br>3. Review charts and alerts</div>',
        unsafe_allow_html=True
    )

    st.markdown("### Input Guidance")
    st.markdown(
        '<div class="sidebar-box">Best input: UNSW-NB15-style CSV.<br><br>Optional fields like <b>label</b> and <b>attack_cat</b> can be present.</div>',
        unsafe_allow_html=True
    )

# =========================
# Header
# =========================
st.markdown('<div class="main-title">🛡️ AI Cybersecurity Threat Detection</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="sub-text">Upload traffic data, launch a threat scan, and review suspicious flows with confidence scores, severity levels, and top-risk alerts.</div>',
    unsafe_allow_html=True
)

# =========================
# Upload section
# =========================
st.markdown('<div class="glass-card">', unsafe_allow_html=True)
st.markdown('<div class="small-title">Upload Traffic Data</div>', unsafe_allow_html=True)

uploaded_file = st.file_uploader("Upload CSV", type=["csv"], label_visibility="collapsed")
run_scan = st.button("Run Threat Scan")

st.markdown('</div>', unsafe_allow_html=True)

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)

    total_rows = len(df)
    total_cols = len(df.columns)
    file_size_mb = getattr(uploaded_file, "size", 0) / (1024 * 1024)

    s1, s2, s3, s4 = st.columns(4)
    with s1:
        st.markdown(
            f'<div class="metric-card"><div class="metric-label">Rows</div><div class="metric-value">{total_rows:,}</div><div class="metric-sub">Traffic records loaded</div></div>',
            unsafe_allow_html=True
        )
    with s2:
        st.markdown(
            f'<div class="metric-card"><div class="metric-label">Columns</div><div class="metric-value">{total_cols:,}</div><div class="metric-sub">Schema inspected</div></div>',
            unsafe_allow_html=True
        )
    with s3:
        st.markdown(
            f'<div class="metric-card"><div class="metric-label">Model</div><div class="metric-value">ExtraTrees</div><div class="metric-sub">Threat classifier active</div></div>',
            unsafe_allow_html=True
        )
    with s4:
        st.markdown(
            f'<div class="metric-card"><div class="metric-label">File Size</div><div class="metric-value">{file_size_mb:.1f} MB</div><div class="metric-sub">Upload received</div></div>',
            unsafe_allow_html=True
        )

    st.markdown(
        '<span class="pill">Schema ready</span>'
        '<span class="pill">Model loaded</span>'
        '<span class="pill">Scan available</span>',
        unsafe_allow_html=True
    )

    st.markdown("### Uploaded Traffic Preview")
    st.dataframe(df.head(12), use_container_width=True, height=280)

    if run_scan:
        with st.spinner("Scanning network traffic..."):
            X = df.drop(columns=["label", "attack_cat"], errors="ignore")
            X = pd.get_dummies(X)
            X = X.reindex(columns=feature_cols, fill_value=0)

            predictions = model.predict(X)
            probabilities = model.predict_proba(X)[:, 1].clip(0.01, 0.99)

            scored_df = df.copy()
            scored_df["prediction"] = predictions
            scored_df["confidence"] = probabilities
            scored_df["threat_score"] = probabilities.round(3)

            def get_severity(score):
                if score > 0.9:
                    return "critical"
                elif score > 0.7:
                    return "high"
                elif score > 0.4:
                    return "medium"
                else:
                    return "low"

            scored_df["severity"] = scored_df["confidence"].apply(get_severity)
            scored_df["message"] = scored_df["prediction"].apply(
                lambda x: "Suspicious traffic detected" if x == 1 else "Normal traffic"
            )

            threat_rows = scored_df[scored_df["prediction"] == 1].copy()
            normal_rows = scored_df[scored_df["prediction"] == 0].copy()

            threats_detected = int(threat_rows.shape[0])
            threat_rate = (threats_detected / total_rows) * 100 if total_rows else 0
            peak_score = float(scored_df["confidence"].max()) if total_rows else 0
            avg_score = float(scored_df["confidence"].mean()) if total_rows else 0

            st.markdown(
                f'<div class="banner">{threats_detected:,} row(s) were flagged as potential threats.</div>',
                unsafe_allow_html=True
            )

            m1, m2, m3, m4 = st.columns(4)
            with m1:
                st.markdown(
                    f'<div class="metric-card"><div class="metric-label">Rows Scored</div><div class="metric-value">{total_rows:,}</div><div class="metric-sub">Full upload processed</div></div>',
                    unsafe_allow_html=True
                )
            with m2:
                st.markdown(
                    f'<div class="metric-card"><div class="metric-label">Threats Detected</div><div class="metric-value">{threats_detected:,}</div><div class="metric-sub">Predicted suspicious flows</div></div>',
                    unsafe_allow_html=True
                )
            with m3:
                st.markdown(
                    f'<div class="metric-card"><div class="metric-label">Threat Rate</div><div class="metric-value">{threat_rate:.1f}%</div><div class="metric-sub">Threat density across rows</div></div>',
                    unsafe_allow_html=True
                )
            with m4:
                st.markdown(
                    f'<div class="metric-card"><div class="metric-label">Peak Score</div><div class="metric-value">{peak_score:.3f}</div><div class="metric-sub">Maximum model confidence</div></div>',
                    unsafe_allow_html=True
                )

            st.markdown(
                f'<span class="pill">Normal rows: {len(normal_rows):,}</span>'
                f'<span class="pill">Threat rows: {len(threat_rows):,}</span>'
                f'<span class="pill">Average score: {avg_score:.3f}</span>'
                f'<span class="pill">Peak score: {peak_score:.3f}</span>',
                unsafe_allow_html=True
            )

            tab1, tab2, tab3 = st.tabs(["Overview", "Scored Data", "Alerts"])

            with tab1:
                left, right = st.columns([1.2, 1])

                with left:
                    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
                    st.markdown('<div class="section-title">Traffic Profile</div>', unsafe_allow_html=True)
                    traffic_profile = pd.DataFrame({
                        "Type": ["Normal", "Threat"],
                        "Count": [len(normal_rows), len(threat_rows)]
                    })
                    st.bar_chart(traffic_profile.set_index("Type"), use_container_width=True)
                    st.markdown('</div>', unsafe_allow_html=True)

                    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
                    st.markdown('<div class="section-title">Confidence Trend</div>', unsafe_allow_html=True)
                    trend_df = scored_df[["confidence"]].head(120).reset_index(drop=True)
                    st.line_chart(trend_df, use_container_width=True)
                    st.markdown('</div>', unsafe_allow_html=True)

                with right:
                    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
                    st.markdown('<div class="section-title">Top Risk Rows</div>', unsafe_allow_html=True)
                    top_cols = [col for col in ["id", "proto", "service", "state", "threat_score"] if col in scored_df.columns]
                    top_risk = scored_df.sort_values("confidence", ascending=False).head(10)
                    if top_cols:
                        st.dataframe(top_risk[top_cols], use_container_width=True, height=350)
                    else:
                        st.dataframe(top_risk[["threat_score", "prediction"]], use_container_width=True, height=350)
                    st.markdown('</div>', unsafe_allow_html=True)

                    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
                    st.markdown('<div class="section-title">Severity Breakdown</div>', unsafe_allow_html=True)
                    severity_counts = scored_df["severity"].value_counts()
                    st.bar_chart(severity_counts, use_container_width=True)
                    st.markdown('</div>', unsafe_allow_html=True)

            with tab2:
                st.markdown('<div class="tab-note">Preview of the scored dataset with model outputs.</div>', unsafe_allow_html=True)
                show_cols = [col for col in ["id", "proto", "service", "state", "prediction", "confidence", "severity", "message"] if col in scored_df.columns]
                if show_cols:
                    st.dataframe(scored_df[show_cols].head(500), use_container_width=True, height=520)
                else:
                    st.dataframe(scored_df.head(500), use_container_width=True, height=520)

                csv_data = scored_df.to_csv(index=False).encode("utf-8")
                st.download_button(
                    "Download Scored CSV",
                    data=csv_data,
                    file_name="scored_threat_results.csv",
                    mime="text/csv"
                )

            with tab3:
                st.markdown('<div class="tab-note">High-priority queue of flows predicted as suspicious.</div>', unsafe_allow_html=True)
                alerts_df = scored_df[scored_df["prediction"] == 1].copy()

                if "attack_cat" not in alerts_df.columns:
                    alerts_df["attack_cat"] = "unknown"

                alerts_df["prediction_text"] = "threat"

                alert_cols = [col for col in ["severity", "prediction_text", "attack_cat", "confidence", "message"] if col in alerts_df.columns]

                if not alerts_df.empty:
                    st.dataframe(alerts_df[alert_cols].head(200), use_container_width=True, height=520)
                else:
                    st.info("No threats detected in this upload.")
else:
    st.info("Upload a CSV file, then click 'Run Threat Scan'.")