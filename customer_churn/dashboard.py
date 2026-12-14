"""Local-first Streamlit dashboard for churn and retention decision support."""
from __future__ import annotations

import json
import tempfile
from pathlib import Path

import pandas as pd
import streamlit as st

from customer_churn.churn_retention import run
from customer_churn.retention_economics import calculate_retention_economics, recommend_action

st.set_page_config(page_title="Customer Retention Intelligence", page_icon="📊", layout="wide")
st.title("Customer Retention Intelligence")
st.caption("Churn risk, customer segmentation and retention economics | Shah Faisal")
st.info(
    "Local-first analysis: upload a CSV to run the model in this app session. "
    "Do not upload data unless you are authorised to process it. Customer-level results "
    "remain in this session and should not be published."
)

with st.sidebar:
    st.header("1. Upload customer data")
    uploaded = st.file_uploader("Telco churn CSV", type=["csv"])
    st.caption("Expected target: Churn (Yes/No). Required fields include customerID, tenure, Contract, MonthlyCharges and TotalCharges.")
    run_model = st.button("Run churn analysis", type="primary", disabled=uploaded is None)
    st.divider()
    st.header("2. Retention scenario assumptions")
    monthly_contribution = st.number_input("Monthly contribution per retained customer", min_value=0.0, value=20.0, step=5.0)
    save_uplift_pct = st.slider("Assumed incremental save uplift (%)", min_value=0, max_value=100, value=10)
    retained_months = st.slider("Expected retained months", min_value=1, max_value=36, value=6)
    incentive_cost = st.number_input("Incentive cost per targeted customer", min_value=0.0, value=10.0, step=1.0)
    contact_cost = st.number_input("Contact / servicing cost per targeted customer", min_value=0.0, value=2.0, step=1.0)

if run_model and uploaded is not None:
    with st.spinner("Validating data, training models and scoring active customers..."):
        with tempfile.TemporaryDirectory(prefix="churn_dashboard_") as tmp:
            tmp_path = Path(tmp)
            data_path = tmp_path / "uploaded_churn_data.csv"
            out_dir = tmp_path / "outputs"
            data_path.write_bytes(uploaded.getvalue())
            summary = run(data_path, out_dir)
            tables = {}
            for file in out_dir.glob("*.csv"):
                tables[file.stem] = pd.read_csv(file)
            st.session_state["churn_summary"] = summary
            st.session_state["churn_tables"] = tables
            st.session_state["churn_filename"] = uploaded.name

if "churn_summary" not in st.session_state:
    st.subheader("Start with your customer dataset")
    st.write("Upload the Telco churn CSV in the sidebar and select **Run churn analysis**.")
    st.markdown(
        "- Compare Logistic Regression, Random Forest and Gradient Boosting.\n"
        "- Review churn drivers, contract and service segments.\n"
        "- Prioritise active customers using out-of-fold historical risk estimates.\n"
        "- Test retention campaign economics using your own assumptions."
    )
    st.stop()

summary = st.session_state["churn_summary"]
tables = st.session_state["churn_tables"]
scores = tables["active_customer_risk_scores"].copy()
scores["risk_band"] = scores["risk_band"].astype(str)
scores["recommended_action"] = scores.apply(lambda row: recommend_action(row.to_dict()), axis=1)

st.caption(f"Analysed file: {st.session_state.get('churn_filename', 'uploaded CSV')} | Historical data, not live customer signals.")
k1, k2, k3, k4 = st.columns(4)
k1.metric("Customers", f"{summary['customers']:,}")
k2.metric("Historical churn", f"{summary['historical_churn_rate']:.1%}")
k3.metric("Holdout ROC-AUC", f"{summary['holdout_roc_auc']:.1%}")
k4.metric("Model", summary["selected_model"])

st.subheader("Model performance")
metrics = tables["model_comparison"]
st.dataframe(metrics.style.format({
    "roc_auc": "{:.1%}", "average_precision": "{:.1%}", "brier_score": "{:.3f}"
}), use_container_width=True, hide_index=True)
left, right = st.columns(2)
with left:
    st.markdown("**Active customer risk bands**")
    risk_counts = scores["risk_band"].value_counts().reindex(
        ["Low", "Moderate", "High", "Very high"], fill_value=0
    )
    st.bar_chart(risk_counts)
with right:
    st.markdown("**Most influential predictive features**")
    drivers = tables["feature_importance"].head(10).set_index("feature")
    st.bar_chart(drivers)

st.subheader("Where churn is concentrated")
segment_tabs = st.tabs(["Contract", "Payment method", "Internet service"])
for tab, key, title in zip(
    segment_tabs,
    ["churn_by_contract", "churn_by_paymentmethod", "churn_by_internetservice"],
    ["Contract", "Payment method", "Internet service"],
):
    with tab:
        if key in tables:
            segment = tables[key].copy()
            st.dataframe(segment.style.format({"churn_rate": "{:.1%}"}), use_container_width=True, hide_index=True)
            st.bar_chart(segment.set_index(segment.columns[0])["churn_rate"])
        else:
            st.caption(f"No {title.lower()} field was available.")

st.subheader("Retention economics scenario")
high_risk = scores[scores["risk_band"].isin(["High", "Very high"])]
econ = calculate_retention_economics(
    eligible_customers=len(high_risk),
    monthly_contribution=monthly_contribution,
    expected_save_uplift=save_uplift_pct / 100,
    retained_months=retained_months,
    incentive_cost=incentive_cost,
    contact_cost=contact_cost,
)
st.caption("Illustrative scenario only. The assumed save uplift is not estimated by the churn classifier and must be tested with a controlled campaign.")
e1, e2, e3, e4 = st.columns(4)
e1.metric("Eligible high-risk customers", f"{econ['eligible_customers']:,}")
e2.metric("Assumed saves", f"{econ['expected_saves']:,.1f}")
e3.metric("Campaign cost", f"{econ['campaign_cost']:,.2f}")
e4.metric("Net benefit", f"{econ['net_benefit']:,.2f}")
if econ["roi"] is not None:
    st.metric("Scenario ROI", f"{econ['roi']:.1%}")
else:
    st.metric("Scenario ROI", "N/A (zero campaign cost)")

st.subheader("Prioritised active-customer list")
minimum_risk = st.slider("Minimum predicted churn probability", 0.0, 1.0, 0.25, 0.05)
filtered = scores[scores["predicted_churn_probability_oof"] >= minimum_risk].copy()
columns = [c for c in [
    "customerID", "tenure", "Contract", "MonthlyCharges",
    "predicted_churn_probability_oof", "risk_band", "recommended_action"
] if c in filtered.columns]
st.dataframe(
    filtered[columns].sort_values("predicted_churn_probability_oof", ascending=False),
    use_container_width=True, hide_index=True
)
st.download_button(
    "Download filtered customer action list",
    filtered[columns].to_csv(index=False).encode("utf-8"),
    file_name="customer_retention_action_list.csv",
    mime="text/csv",
)

st.subheader("Threshold trade-offs")
thresholds = tables["threshold_analysis"]
st.dataframe(thresholds.style.format({"threshold": "{:.0%}", "precision": "{:.1%}", "recall": "{:.1%}"}), use_container_width=True, hide_index=True)

st.warning(
    "Decision-use limitations: the dataset is a historical snapshot; random holdout is not temporal validation; "
    "probability calibration and fairness checks are still required. Retention ROI is assumption-driven, not "
    "measured uplift. Have a human review every customer action."
)
