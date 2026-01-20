import streamlit as st
from utils import load_data, get_states, get_districts, get_pincodes, _file_hash

from analysis import (
    filter_by_location,
    compute_basic_metrics,
    compute_child_trend,
    compute_demographic_trend,
    compute_biometric_trend,
)
from visuals import (
    plot_age_pie_bar,
    plot_child_trend,
    plot_demo_trend,
    plot_bio_trend,
)

st.set_page_config(page_title="UIDAI Pincode Analytics", layout="wide")

# ---------- LOAD DATA FAST ----------
enroll_hash = _file_hash("data/Enroll_Clean.csv")
demo_hash = _file_hash("data/Demo_Clean.csv")
bio_hash = _file_hash("data/Bio_Clean.csv")

enroll_df, demo_df, bio_df = load_data(enroll_hash, demo_hash, bio_hash)


# ---------- SIDEBAR INPUT ----------
with st.sidebar:
    st.header("🔎 Select Location")

    states = get_states(enroll_df)
    selected_state = st.selectbox("State", states, index=0)

    districts = get_districts(enroll_df, selected_state)
    selected_district = st.selectbox("District", districts, index=0)

    pincodes = get_pincodes(enroll_df, selected_state, selected_district)
    selected_pincode = st.selectbox("Pincode", pincodes, index=0)

# ---------- MAIN DASHBOARD ----------
st.title("📍 Aadhaar Pincode-Level Analytics System")

def show_recommendation_dashboard(metrics, child_status, demo_status):
    st.markdown("## 📝 Recommended Actions")

    col1, col2, col3, col4 = st.columns(4)

    # =================== CARD 1: COVERAGE GAP ===================
    with col1:

        gap = metrics["gap_percent"]

        if gap > 30:
            gap_risk = "HIGH RISK"
            gap_color = "#D32F2F"
            gap_reason = "because gap > 30%"
            gap_actions = """
            <ul>
            <li>Open temporary Aadhaar camps</li>
            <li>School & Anganwadi drives</li>
            <li>Mobile enrollment vans</li>
            </ul>
            """
        elif gap > 10:
            gap_risk = "MEDIUM RISK"
            gap_color = "#F57C00"
            gap_reason = "because 10% < gap ≤ 30%"
            gap_actions = """
            <ul>
            <li>Targeted awareness campaign</li>
            <li>Strengthen existing centers</li>
            <li>Community outreach</li>
            </ul>
            """
        else:
            gap_risk = "LOW RISK"
            gap_color = "#2E7D32"
            gap_reason = "because gap < 10%"
            gap_actions = """
            <ul>
            <li>Routine monitoring</li>
            <li>No urgent action required</li>
            </ul>
            """

        st.markdown(
            f"""
            <div style="
            background-color:#FFFFFF;
            color:black;
            padding:15px;
            border-radius:10px;
            border-left:6px solid {gap_color};
            ">
            <h4 style="color:black;">📊 Coverage Gap</h4>
            <h2 style="color:black;">{gap}%</h2>
            <b>Risk Level:</b> {gap_risk} <br>
            <b>Condition:</b> {gap_reason} <br><br>
            <b>Actions:</b>
            {gap_actions}
            </div>
            """,
            unsafe_allow_html=True,
        )

    # =================== CARD 2: BIOMETRIC QUALITY ===================
    with col2:

        qratio = metrics["quality_ratio"]

        if qratio > 1.2:
            bio_risk = "MEDIUM-HIGH RISK"
            bio_color = "#F57C00"
            bio_reason = "because ratio > 1.2"
            bio_actions = """
            <ul>
            <li>Audit biometric devices</li>
            <li>Retrain operators</li>
            <li>Increase maintenance checks</li>
            </ul>
            """
        elif qratio > 0.8:
            bio_risk = "MEDIUM RISK"
            bio_color = "#FBC02D"
            bio_reason = "because 0.8 < ratio ≤ 1.2"
            bio_actions = """
            <ul>
            <li>Monitor biometric centers</li>
            <li>Periodic device checks</li>
            </ul>
            """
        else:
            bio_risk = "LOW RISK"
            bio_color = "#2E7D32"
            bio_reason = "because ratio ≤ 0.8"
            bio_actions = """
            <ul>
            <li>Quality acceptable</li>
            <li>Routine monitoring only</li>
            </ul>
            """

        st.markdown(
            f"""
            <div style="
            background-color:#FFFFFF;
            color:black;
            padding:15px;
            border-radius:10px;
            border-left:6px solid {bio_color};
            ">
            <h4 style="color:black;">🔧 Biometric Quality</h4>
            <h2 style="color:black;">{qratio}</h2>
            <b>Risk Level:</b> {bio_risk} <br>
            <b>Condition:</b> {bio_reason} <br><br>
            <b>Actions:</b>
            {bio_actions}
            </div>
            """,
            unsafe_allow_html=True,
        )

    # =================== CARD 3: CHILD ENROLLMENT ===================
    with col3:

        if child_status == "increasing":
            child_color = "#2E7D32"
            child_reason = "because last month > first month"
            child_actions = """
            <ul>
            <li>Link Aadhaar with school benefits</li>
            <li>Strengthen school drives</li>
            <li>Mid-day meal & scholarship integration</li>
            </ul>
            """
        else:
            child_color = "#FBC02D"
            child_reason = "because trend is not increasing"
            child_actions = """
            <ul>
            <li>Conduct school-based enrollment camps</li>
            <li>Door-to-door awareness in low-coverage areas</li>
            </ul>
            """

        st.markdown(
            f"""
            <div style="
            background-color:#FFFFFF;
            color:black;
            padding:15px;
            border-radius:10px;
            border-left:6px solid {child_color};
            ">
            <h4 style="color:black;">📚 Child Enrollment</h4>
            <h3 style="color:black;">{child_status.upper()}</h3>
            <b>Condition:</b> {child_reason} <br><br>
            <b>Actions:</b>
            {child_actions}
            </div>
            """,
            unsafe_allow_html=True,
        )

    # =================== CARD 4: INFRASTRUCTURE ===================
    with col4:

        if demo_status == "increasing":
            infra_color = "#1976D2"
            infra_reason = "because population trend is rising"
            infra_actions = """
            <ul>
            <li>Expand Aadhaar centers</li>
            <li>Add more operators</li>
            <li>Improve local facilities</li>
            </ul>
            """
        else:
            infra_color = "#7B1FA2"
            infra_reason = "because population trend is stable"
            infra_actions = """
            <ul>
            <li>Maintain current infrastructure</li>
            <li>Routine monitoring</li>
            </ul>
            """

        st.markdown(
            f"""
            <div style="
            background-color:#FFFFFF;
            color:black;
            padding:15px;
            border-radius:10px;
            border-left:6px solid {infra_color};
            ">
            <h4 style="color:black;">🏗️ Infrastructure</h4>
            <h3 style="color:black;">{demo_status.upper()}</h3>
            <b>Condition:</b> {infra_reason} <br><br>
            <b>Actions:</b>
            {infra_actions}
            </div>
            """,
            unsafe_allow_html=True,
        )



def run_analysis(state, district, pincode):
    e_pin = filter_by_location(enroll_df, state, district, pincode)
    d_pin = filter_by_location(demo_df, state, district, pincode)
    b_pin = filter_by_location(bio_df, state, district, pincode)

    if e_pin.empty and d_pin.empty and b_pin.empty:
        st.error("No data found for this location.")
        return

    st.header(f"📌 Analysis for: {state.title()} | {district} | {pincode}")

    metrics = compute_basic_metrics(e_pin, d_pin, b_pin)

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Total Enrollment", metrics["total_enrollment"])
    c2.metric("Total Demographic", metrics["total_demographic"])
    c3.metric("Coverage Gap (%)", f"{metrics['gap_percent']}%")
    c4.metric("Biometric Quality Ratio", metrics["quality_ratio"])

    # ---- SMALL PIE + BAR ----
    st.subheader("📊 Enrollment Distribution (Small View)")
    st.pyplot(plot_age_pie_bar(e_pin))

    # ---- MONTH-WISE TRENDS ----
    st.subheader("📈 Month-wise Trends")

    child_trend, child_status = compute_child_trend(e_pin)
    demo_trend, demo_status = compute_demographic_trend(d_pin)
    bio_trend, bio_status = compute_biometric_trend(b_pin)

    col1, col2, col3 = st.columns(3)
    with col1:
        st.pyplot(plot_child_trend(child_trend))
    with col2:
        st.pyplot(plot_demo_trend(demo_trend))
    with col3:
        st.pyplot(plot_bio_trend(bio_trend))

    # ---- DASHBOARD RECOMMENDATIONS ----
    show_recommendation_dashboard(metrics, child_status, demo_status)

# AUTO RUN ON INPUT CHANGE
run_analysis(selected_state, selected_district, selected_pincode)
