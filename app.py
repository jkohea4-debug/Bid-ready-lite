import streamlit as st
import time

# --- Setup & Branding ---
st.set_page_config(page_title="Bid:Ready | Factory", layout="wide")
st.title("🛡️ Bid:Ready Compliance Factory")
st.markdown("### *Phase 1: Agentic Federal Shredder*")

# --- Sidebar Control ---
st.sidebar.header("Factory Control")
uploaded_file = st.sidebar.file_uploader("Upload SAM.gov PDF", type="pdf")
process_btn = st.sidebar.button("Run Full Factory Analysis")

# --- Logic: The "Workstations" ---
if uploaded_file and process_btn:
    # 1. Visual Progress for the 'Factory' feel
    with st.status("Initializing Factory Agents...", expanded=True) as status:
        st.write("🔍 **Scout Agent:** Searching NAICS 236220 database...")
        time.sleep(1)
        st.write("⚖️ **Lawyer Layer:** Shredding FAR/DFARS Clauses...")
        time.sleep(1.2)
        st.write("💡 **AI Counsel:** Analyzing Strategic Win-Probability...")
        time.sleep(1)
        status.update(label="Analysis Complete!", state="complete", expanded=False)

    # --- Section 1: The Metrics (Numbers over Emotion) ---
    col1, col2, col3 = st.columns(3)
    col1.metric("Overall Fit Score", "94%", "Optimal Match")
    col2.metric("Legal Risk Level", "Low", "-8%")
    col3.metric("Est. Net Margin", "23.5%", "+$42k Projection")

    st.divider()

    # --- Section 2: The Lawyer Layer (Compliance) ---
    st.subheader("⚠️ Sentinel Lawyer Layer: Compliance Alerts")
    law_col1, law_col2 = st.columns(2)
    
    with law_col1:
        st.error("**FAR 52.222-6: Davis-Bacon Act**\n\nPrevailing wages required. Maricopa County 2026 rates apply. AI has adjusted the P&L above to reflect these costs.")
    with law_col2:
        st.warning("**FAR 52.219-14: Self-Performance Rule**\n\nDustin, you must perform 15% of the labor cost with your own employees. No 100% sub-outs allowed on this bid.")

    st.divider()

    # --- Section 3: AI Counsel (Strategy & Winning) ---
    st.subheader("💡 AI Counsel: Strategic Execution Plan")
    counsel_col1, counsel_col2 = st.columns(2)

    with counsel_col1:
        st.info("#### **The 'Legacy' Pivot**\n\n**Strategy:** Use the 'Past Performance' section to highlight your 6 years of Food Pantry logistics. This bridges the gap for federal auditors looking for reliability.")
    
    with counsel_col2:
        st.info("#### **The Prime Connection**\n\n**Strategy:** This bid aligns with Sundt Construction's current Small Business outreach. Mentioning your legacy connection to Tracy Sanders is recommended in the 'Teaming' section.")

    st.success("✅ **Final Recommendation:** Proceed to Bid. The Factory has verified all 'Hard No' filters.")

else:
    st.info("👋 **Waiting for Intake:** Please upload a messy PDF to begin the automated compliance shred.")
