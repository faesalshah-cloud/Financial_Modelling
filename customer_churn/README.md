# Customer Churn Prediction & Retention Analytics

A reproducible machine-learning case study using the Telco Customer Churn dataset. The project identifies churn patterns, compares predictive classifiers, scores active customers using out-of-fold probabilities, and translates the results into targeted retention programmes.

## Scope

- Data validation and numeric cleaning of `TotalCharges`
- Stratified 80/20 holdout evaluation of Logistic Regression, Random Forest and Gradient Boosting
- ROC-AUC, average precision and Brier score comparison
- Permutation-based feature importance
- Contract, payment-method and internet-service churn segmentation
- Threshold trade-off analysis for campaign capacity
- Five-fold out-of-fold risk estimates for historical active customers
- Refit model artifact for future scoring experiments

## Dataset

Use the public IBM/Kaggle-style Telco Customer Churn CSV locally. The expected file includes `customerID`, `Churn`, `tenure`, `Contract`, `MonthlyCharges` and `TotalCharges`, alongside the other customer attributes.

**Do not commit the raw customer file, customer-level predictions, or model artifacts to this public repository.** Place the CSV outside version control and pass its local path to the script.

## Run locally

From the repository root:

```bash
python -m pip install -r requirements.txt
python customer_churn/churn_retention.py --data /path/to/WA_Fn-UseC_-Telco-Customer-Churn.csv --output customer_churn/outputs
```

Generated outputs include model metrics, threshold analysis, feature importance, aggregate segment tables, local customer risk scores, a serialized model and a JSON summary. The output directory and sensitive files are excluded by `.gitignore`.

## Historical case-study findings

On the supplied 7,043-row dataset, historical churn is approximately 26.54%. Month-to-month customers have a 42.71% churn rate versus 11.27% for one-year contracts and 2.83% for two-year contracts. Customers with six months or less tenure have a 52.94% historical churn rate.

A Gradient Boosting baseline achieved holdout ROC-AUC 0.8435, average precision 0.6643 and Brier score 0.1358 in the recorded analysis. A 0.35 threshold identified 265 of 374 churners in the holdout (70.9% recall), with 206 false positives. These figures are reproducibility reference points, not guaranteed results across library versions or different data splits.

## Retention playbook

| Segment | Suggested programme | Primary measure |
|---|---|---|
| New customers, first 90 days | Guided onboarding, service checks and early satisfaction follow-up | 90-day retention |
| Month-to-month customers | Relevant annual-plan incentive and plan review | Contract conversion and incremental margin |
| High monthly charges | Bill review and right-sized plan | Retention and revenue per customer |
| Customers lacking support/security add-ons | Targeted service trial or bundle | Offer uptake and retained contribution |
| High predicted risk | Human-reviewed, personalised outreach | Incremental save rate |

Do not offer discounts solely because a model score is high. Compare expected retained contribution with incentive and contact costs, and use controlled experiments to measure incremental uplift.

## Limitations and responsible use

- The dataset is a historical snapshot, not a live feed.
- Random holdout performance is not a substitute for out-of-time validation.
- Risk probabilities require calibration checks before being interpreted as true probabilities.
- Feature importance is predictive association, not causal explanation.
- No customer lifetime value, campaign cost, offer response or treatment-control data is supplied; retention ROI and causal uplift cannot be calculated from this dataset alone.
- Review fairness, privacy, consent, data retention and applicable laws before operational use.
- The sample's customer identifiers and individual risk scores must remain local.

## Next steps

1. Add out-of-time validation on later customer cohorts.
2. Calibrate probabilities and monitor drift.
3. Integrate customer contribution margin and retention costs.
4. Run randomised retention experiments and estimate uplift.
5. Build a Power BI or Streamlit dashboard using aggregate, privacy-safe outputs.
