# Customer Churn Prediction & Retention Analytics

A reproducible machine-learning case study using the Telco Customer Churn dataset. It identifies churn patterns, compares predictive classifiers, scores active customers using out-of-fold probabilities, and translates findings into targeted retention programmes.

## Interactive retention dashboard

A local-first Streamlit dashboard provides model performance, risk-band distribution, predictive drivers, churn segment analysis, customer-level action prompts, threshold trade-offs and an assumption-based retention economics calculator.

Run from the repository root:

```bash
python -m pip install -r requirements.txt
streamlit run customer_churn/dashboard.py
```

Upload the CSV through the sidebar and select **Run churn analysis**. The dashboard processes the uploaded file locally in the app process. Do not deploy it publicly with identifiable customer data or share customer-level downloads.

## Model pipeline

- Data validation and numeric cleaning of `TotalCharges`
- Stratified 80/20 holdout evaluation of Logistic Regression, Random Forest and Gradient Boosting
- ROC-AUC, average precision and Brier score comparison
- Permutation-based feature importance
- Contract, payment-method and internet-service churn segmentation
- Threshold trade-off analysis for campaign capacity
- Five-fold out-of-fold risk estimates for historical active customers
- Refit model artifact for future scoring experiments

## Dataset

Use the Telco Customer Churn CSV locally. Expected fields include `customerID`, `Churn`, `tenure`, `Contract`, `MonthlyCharges` and `TotalCharges`, alongside other customer attributes.

**Do not commit the raw customer file, customer-level predictions, or model artifacts to this public repository.** The repository ignore rules exclude common data and output paths.

## Historical case-study findings

On the supplied 7,043-row dataset, historical churn is approximately 26.54%. Month-to-month customers have a 42.71% churn rate versus 11.27% for one-year contracts and 2.83% for two-year contracts. Customers with six months or less tenure have a 52.94% historical churn rate.

A Gradient Boosting baseline achieved holdout ROC-AUC 0.8435, average precision 0.6643 and Brier score 0.1358 in the recorded analysis. These figures are reference points from the prior run, not guaranteed results across library versions or different splits.

## Retention playbook

| Segment | Suggested programme | Primary measure |
|---|---|---|
| New customers, first 90 days | Guided onboarding, service checks and early satisfaction follow-up | 90-day retention |
| Month-to-month customers | Relevant annual-plan incentive and plan review | Contract conversion and incremental margin |
| High monthly charges | Bill review and right-sized plan | Retention and revenue per customer |
| Customers lacking support/security add-ons | Targeted service trial or bundle | Offer uptake and retained contribution |
| High predicted risk | Human-reviewed, personalised outreach | Incremental save rate |

The dashboard's ROI calculator uses user-entered contribution, assumed save uplift, retained months and campaign costs. It is a scenario calculator, not causal uplift measurement. Run controlled experiments to estimate incremental saves before using ROI for budget approval.

## Limitations and responsible use

- The dataset is a historical snapshot, not a live feed.
- Random holdout performance is not a substitute for out-of-time validation.
- Risk probabilities require calibration checks before being interpreted as true probabilities.
- Feature importance is predictive association, not causal explanation.
- No customer lifetime value, campaign cost, offer response or treatment-control data is supplied; retention ROI and causal uplift cannot be calculated from the dataset alone.
- Review fairness, privacy, consent, data retention and applicable laws before operational use.
- Customer identifiers and individual risk scores must remain local and access-controlled.
