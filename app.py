import streamlit as st

st.set_page_config(
    page_title="InvestWise",
    page_icon="📈",
    layout="wide"
)

# Dark professional dashboard
st.title("📈 InvestWise")
st.caption("BUSINESS INVESTMENT FEASIBILITY ANALYZER")
st.markdown("## Make smarter investment decisions")
st.write("Evaluate equipment purchases, business expansions, and new investment ideas.")

# Session counters
if "total" not in st.session_state:
    st.session_state.total = 0
if "positive" not in st.session_state:
    st.session_state.positive = 0

# Dashboard metrics
c1, c2, c3 = st.columns(3)
c1.metric("Projects analyzed", st.session_state.total)
c2.metric("Positive NPV projects", st.session_state.positive)
c3.metric("Analysis tools", "NPV • IRR • PI")

st.divider()
st.subheader("Investment analyzer")
st.write("Enter your project details below.")

with st.form("investment_form"):
    project_name = st.text_input("Project name", placeholder="e.g. New production machine")

    col1, col2 = st.columns(2)
    with col1:
        investment = st.number_input("Initial investment ($)", min_value=0.0, value=50000.0, step=1000.0)
        discount_percent = st.number_input("Discount rate (%)", min_value=0.0, max_value=100.0, value=10.0)
    with col2:
        years = st.number_input("Project duration (years)", min_value=1, max_value=30, value=5, step=1)
        annual_cash_flow = st.number_input("Annual cash inflow ($)", min_value=0.0, value=15000.0, step=500.0)

    submitted = st.form_submit_button("Calculate feasibility", type="primary")

if submitted:
    if not project_name.strip():
        st.error("Please enter a project name.")
    elif investment <= 0:
        st.error("Initial investment must be greater than zero.")
    else:
        rate = discount_percent / 100
        present_value_inflows = 0.0

        # Discount each equal annual cash inflow
        for year in range(1, int(years) + 1):
            present_value_inflows += annual_cash_flow / ((1 + rate) ** year)

        npv = present_value_inflows - investment
        profitability_index = present_value_inflows / investment

        # Estimate IRR by binary search for equal annual cash flows
        irr = None
        if annual_cash_flow * years >= investment:
            low, high = -0.99, 10.0
            for _ in range(200):
                mid = (low + high) / 2
                pv = sum(
                    annual_cash_flow / ((1 + mid) ** year)
                    for year in range(1, int(years) + 1)
                )
                if pv > investment:
                    low = mid
                else:
                    high = mid
            irr = (low + high) / 2

        st.session_state.total += 1
        if npv > 0:
            st.session_state.positive += 1

        st.divider()
        st.subheader(f"Results: {project_name}")

        r1, r2, r3 = st.columns(3)
        r1.metric("Net Present Value (NPV)", f"${npv:,.2f}")
        r2.metric("Internal Rate of Return (IRR)", "Not reached" if irr is None else f"{irr * 100:.2f}%")
        r3.metric("Profitability Index", f"{profitability_index:.2f}")

        if npv > 0:
            st.success("Potentially feasible: the project has a positive NPV at the selected discount rate.")
        elif npv < 0:
            st.warning("Review required: the project has a negative NPV at the selected discount rate.")
        else:
            st.info("Break-even: the project's NPV is approximately zero.")

        st.caption(
            "This is an educational estimate based on equal annual cash inflows. "
            "It excludes taxes, inflation, changing yearly cash flows, financing costs, and terminal value."
        )

st.divider()
st.subheader("How it works")
a, b, c = st.columns(3)
a.markdown("**1. Enter assumptions**")
a.write("Add the investment cost, expected yearly cash inflow, project duration, and discount rate.")
b.markdown("**2. Review metrics**")
b.write("Understand NPV, IRR, and profitability index.")
c.markdown("**3. Make an informed choice**")
c.write("Consider the results alongside business risks and realistic assumptions.")

st.caption("© 2026 InvestWise | Business Investment Feasibility Analyzer")
