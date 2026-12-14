"""Telco customer churn modelling and retention analytics.

Raw customer data and customer-level scores are intentionally kept local.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import GradientBoostingClassifier, RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.inspection import permutation_importance
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    average_precision_score, brier_score_loss, confusion_matrix, roc_auc_score
)
from sklearn.model_selection import StratifiedKFold, cross_val_predict, train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

TARGET = "Churn"
ID = "customerID"


def load_data(path: str | Path) -> pd.DataFrame:
    df = pd.read_csv(path)
    required = {TARGET, ID, "tenure", "Contract", "MonthlyCharges", "TotalCharges"}
    missing = required.difference(df.columns)
    if missing:
        raise ValueError(f"Dataset is missing required columns: {sorted(missing)}")
    if df[ID].duplicated().any():
        raise ValueError("customerID must be unique")
    if not set(df[TARGET].dropna().unique()).issubset({"Yes", "No"}):
        raise ValueError("Churn must contain Yes/No labels")
    df = df.copy()
    df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce")
    return df


def build_pipeline(model) -> Pipeline:
    categorical = list(model["categorical"])
    numeric = list(model["numeric"])
    preprocessor = ColumnTransformer([
        ("categorical", Pipeline([
            ("impute", SimpleImputer(strategy="most_frequent")),
            ("encode", OneHotEncoder(handle_unknown="ignore")),
        ]), categorical),
        ("numeric", Pipeline([
            ("impute", SimpleImputer(strategy="median")),
            ("scale", StandardScaler()),
        ]), numeric),
    ])
    return Pipeline([("preprocess", preprocessor), ("classifier", model["estimator"])])


def prepare_features(df: pd.DataFrame):
    X = df.drop(columns=[TARGET, ID], errors="ignore").copy()
    categorical = X.select_dtypes(include=["object", "category", "bool"]).columns.tolist()
    numeric = X.select_dtypes(exclude=["object", "category", "bool"]).columns.tolist()
    return X, {"categorical": categorical, "numeric": numeric}


def segment_churn(df: pd.DataFrame, column: str) -> pd.DataFrame:
    result = (df.groupby(column, dropna=False)[TARGET]
              .agg(customers="size", churn_rate=lambda s: (s == "Yes").mean())
              .reset_index()
              .sort_values("churn_rate", ascending=False))
    return result


def threshold_report(y_true, probabilities, thresholds=(0.25, 0.30, 0.35, 0.40, 0.45, 0.50)):
    rows = []
    y_true = np.asarray(y_true)
    for threshold in thresholds:
        predicted = np.asarray(probabilities) >= threshold
        tn, fp, fn, tp = confusion_matrix(y_true, predicted, labels=[0, 1]).ravel()
        rows.append({
            "threshold": threshold,
            "precision": tp / (tp + fp) if tp + fp else 0.0,
            "recall": tp / (tp + fn) if tp + fn else 0.0,
            "customers_flagged": int(predicted.sum()),
            "true_churners_identified": int(tp),
            "false_positives": int(fp),
            "missed_churners": int(fn),
        })
    return pd.DataFrame(rows)


def run(data_path: str | Path, output_dir: str | Path, random_state: int = 42):
    df = load_data(data_path)
    y = (df[TARGET] == "Yes").astype(int)
    X, schema = prepare_features(df)
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.20, random_state=random_state, stratify=y
    )

    candidates = {
        "Logistic Regression": LogisticRegression(max_iter=3000, class_weight="balanced"),
        "Random Forest": RandomForestClassifier(
            n_estimators=400, min_samples_leaf=4, class_weight="balanced_subsample",
            random_state=random_state, n_jobs=-1
        ),
        "Gradient Boosting": GradientBoostingClassifier(random_state=random_state),
    }
    fitted, metric_rows = {}, []
    for name, estimator in candidates.items():
        pipe = build_pipeline({**schema, "estimator": estimator})
        pipe.fit(X_train, y_train)
        probability = pipe.predict_proba(X_test)[:, 1]
        fitted[name] = pipe
        metric_rows.append({
            "model": name,
            "roc_auc": roc_auc_score(y_test, probability),
            "average_precision": average_precision_score(y_test, probability),
            "brier_score": brier_score_loss(y_test, probability),
        })

    metrics = pd.DataFrame(metric_rows).sort_values(
        ["roc_auc", "average_precision"], ascending=False
    )
    selected_name = metrics.iloc[0]["model"]
    selected = fitted[selected_name]
    test_probability = selected.predict_proba(X_test)[:, 1]

    importance = permutation_importance(
        selected, X_test, y_test, n_repeats=8, random_state=random_state,
        scoring="roc_auc", n_jobs=-1
    )
    drivers = pd.DataFrame({
        "feature": X.columns,
        "permutation_importance": importance.importances_mean,
    }).sort_values("permutation_importance", ascending=False)

    # OOF probabilities avoid using each customer's own target to estimate
    # historical active-customer risk. This is for prioritisation, not live deployment.
    cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=random_state)
    oof_probability = cross_val_predict(
        build_pipeline({**schema, "estimator": candidates[selected_name]}),
        X, y, cv=cv, method="predict_proba", n_jobs=-1
    )[:, 1]
    score_columns = [ID, "tenure", "Contract", "MonthlyCharges", "TotalCharges"]
    score_columns += [c for c in ("TechSupport", "OnlineSecurity") if c in df.columns]
    scored = df.loc[df[TARGET] == "No", score_columns].copy()
    scored["predicted_churn_probability_oof"] = oof_probability[df[TARGET].eq("No").to_numpy()]
    scored["risk_band"] = pd.cut(
        scored["predicted_churn_probability_oof"],
        bins=[-0.001, 0.25, 0.50, 0.75, 1.001],
        labels=["Low", "Moderate", "High", "Very high"]
    )

    # Refit selected estimator on all available history for future scoring.
    final_model = build_pipeline({**schema, "estimator": candidates[selected_name]})
    final_model.fit(X, y)

    output = Path(output_dir)
    output.mkdir(parents=True, exist_ok=True)
    metrics.to_csv(output / "model_comparison.csv", index=False)
    threshold_report(y_test, test_probability).to_csv(output / "threshold_analysis.csv", index=False)
    drivers.to_csv(output / "feature_importance.csv", index=False)
    for column in ("Contract", "PaymentMethod", "InternetService"):
        if column in df.columns:
            segment_churn(df, column).to_csv(output / f"churn_by_{column.lower()}.csv", index=False)
    scored.to_csv(output / "active_customer_risk_scores.csv", index=False)
    joblib.dump(final_model, output / "churn_model.joblib")
    summary = {
        "customers": int(len(df)),
        "churned_customers": int(y.sum()),
        "historical_churn_rate": float(y.mean()),
        "selected_model": selected_name,
        "holdout_design": "80/20 stratified split; single random holdout",
        "holdout_roc_auc": float(roc_auc_score(y_test, test_probability)),
        "holdout_average_precision": float(average_precision_score(y_test, test_probability)),
        "holdout_brier_score": float(brier_score_loss(y_test, test_probability)),
        "active_customer_risk_bands": {
            str(k): int(v) for k, v in scored["risk_band"].value_counts().items()
        },
        "warning": "Historical sample estimates; validate temporally and calibrate before production use."
    }
    (output / "model_summary.json").write_text(json.dumps(summary, indent=2))
    return summary


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", required=True, help="Path to the local Telco churn CSV")
    parser.add_argument("--output", default="outputs", help="Local output directory")
    args = parser.parse_args()
    print(json.dumps(run(args.data, args.output), indent=2))


if __name__ == "__main__":
    main()
