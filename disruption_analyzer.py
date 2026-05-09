import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# --- CONFIGURATION & STYLING ---
st.set_page_config(page_title="Disruption Response Analyzer", layout="wide")

st.title("🛡️ Disruption Response Analyzer")
st.markdown("""
This tool evaluates an organization's readiness to survive technological disruption based on lessons 
learned from the **Kodak vs. Fujifilm** cases. [Source: MG-2007 Assignment]
""")

# --- SIDEBAR: INPUT SCORING ---
st.sidebar.header("Step 1: Score the Dimensions")
st.sidebar.info("Score each dimension from 1 (Critically Unprepared) to 5 (Disruption Leader).")

# Dimensions and Weights (Strategic Clarity & Org Flexibility are weighted higher)
dimensions = {
    "Strategic Clarity": {"weight": 2.0, "help": "Leadership's acknowledgement and planning for disruptive shifts."},
    "Technology Sensing": {"weight": 1.0, "help": "Capability to identify and evaluate emerging tech early."},
    "Innovation Maturity": {"weight": 1.0, "help": "Moving from ideation to market-ready products with a coherent strategy."},
    "Organizational Flexibility": {"weight": 2.0, "help": "Ability to pivot structures and resources quickly without internal inertia."},
    "Ecosystem Openness": {"weight": 1.0, "help": "Willingness to partner or license technology externally."},
    "Capability Development": {"weight": 1.0, "help": "Focus on building new technical and human skills for future changes."},
    "Leadership & Culture": {"weight": 1.0, "help": "Proactivity and willingness to challenge the 'status quo'."},
    "Ethical Responsibility": {"weight": 1.0, "help": "Integration of responsible innovation and societal impact."}
}

user_scores = {}
for dim, info in dimensions.items():
    user_scores[dim] = st.sidebar.slider(dim, 1.0, 5.0, 3.0, step=0.5, help=info["help"])

# --- CALCULATION LOGIC ---
total_weighted_score = sum(user_scores[d] * dimensions[d]["weight"] for d in dimensions)
total_weight = sum(info["weight"] for info in dimensions.values())
readiness_score = round(total_weighted_score / total_weight, 2)

# --- MAIN DASHBOARD LAYOUT ---
col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("Analysis Results")
    
    # Big Metric Display
    if readiness_score >= 4.5:
        st.success(f"Readiness Score: {readiness_score} / 5.0 (Adaptable Leader)")
    elif readiness_score >= 3.0:
        st.warning(f"Readiness Score: {readiness_score} / 5.0 (Vulnerable Incumbent)")
    else:
        st.error(f"Readiness Score: {readiness_score} / 5.0 (High Failure Risk)")

    # Radar Chart Visualization
    df_plot = pd.DataFrame(dict(
        r=list(user_scores.values()),
        theta=list(user_scores.keys())
    ))
    
    fig = px.line_polar(df_plot, r='r', theta='theta', line_close=True)
    fig.update_traces(fill='toself', line_color='#FF4B4B')
    fig.update_layout(
        polar=dict(radialaxis=dict(visible=True, range=[0, 5])),
        showlegend=False,
        title="Dimension-wise Breakdown"
    )
    st.plotly_chart(fig, use_container_width=True)

with col2:
    st.subheader("Strategic Interpretation")
    
    # Automated Logic-Based Findings
    if readiness_score < 3.0:
        st.markdown(f"**Warning:** The organization is currently mirroring **Kodak's trajectory**. High 'status quo bias' and structural inertia are likely present.")
    elif user_scores["Organizational Flexibility"] < 3.0:
        st.markdown(f"**Critical Issue:** Even with good technology sensing, your **Rigid Structure** may prevent you from pivoting, similar to Kodak's 'internal architecture' issues.")
    else:
        st.markdown("**Insight:** The firm shows signs of **Ambidexterity**, effectively balancing legacy operations with new innovation.")

    st.divider()
    st.subheader("Strategic Recommendations")
    # Dynamic recommendations based on low scores
    low_scores = [d for d, s in user_scores.items() if s < 3.5]
    
    if "Organizational Flexibility" in low_scores or "Leadership & Culture" in low_scores:
        st.write("1. **Structural Decoupling:** Create a separate digital subsidiary with its own budget and culture to innovate free of legacy norms.")
    else:
        st.write("1. **Continuous Innovation:** Implement a system of screenings to respond more quickly to market shifts.")
        
    if "Ecosystem Openness" in low_scores or "Capability Development" in low_scores:
        st.write("2. **Strategic Partnerships:** Pursue 'open innovation' and licensing to bring in outside expert capabilities.")
    else:
        st.write("2. **Aggressive Diversification:** Pivot toward related digital ecosystems to reduce reliance on declining core products.")

# --- FOOTER: ETHICS & LIMITS ---
st.divider()
with st.expander("View Assumptions, Limitations & Ethical Reflection [Part E]"):
    st.markdown("""
    * **Subjectivity:** Scoring relies on managerial judgment; 'status quo bias' may lead to over-optimism.
    * **Information Gap:** The analyzer may miss internal organizational friction that isn't publicly visible.
    * **Ethics:** The tool prioritizes survival/profit; users should manually assess if 'self-destructive' innovation actions impact employees or society unfairly.
    """)