"""Train and evaluate the CS/IT placement pipeline."""

from __future__ import annotations

import json
from pathlib import Path

import joblib
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.naive_bayes import GaussianNB
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    f1_score,
    precision_score,
    recall_score,
    roc_auc_score,
)
from sklearn.model_selection import StratifiedKFold, cross_val_score, train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

from utils.validation import (
    CATEGORICAL_FEATURES,
    FEATURE_COLUMNS,
    NUMERIC_FEATURES,
    TARGET_COLUMN,
)

DATA_PATH = Path("data/cs_it_placement_data.csv")
MODEL_PATH = Path("models/placement_pipeline.joblib")
METRICS_PATH = Path("reports/metrics.json")
RANDOM_STATE = 42


def build_preprocessor():
    numeric_pipeline = Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="median")),
            ("scaler", StandardScaler()),
        ]
    )
    categorical_pipeline = Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="most_frequent")),
            ("onehot", OneHotEncoder(handle_unknown="ignore", sparse_output=False)),
        ]
    )
    return ColumnTransformer(
        transformers=[
            ("numeric", numeric_pipeline, NUMERIC_FEATURES),
            ("categorical", categorical_pipeline, CATEGORICAL_FEATURES),
        ]
    )


def make_pipeline(classifier):
    return Pipeline(
        steps=[
            ("preprocessor", build_preprocessor()),
            ("classifier", classifier),
        ]
    )


def main():
    frame = pd.read_csv(DATA_PATH)
    missing_columns = set(FEATURE_COLUMNS + [TARGET_COLUMN]) - set(frame.columns)
    if missing_columns:
        raise ValueError(f"Dataset is missing columns: {sorted(missing_columns)}")

    features = frame[FEATURE_COLUMNS]
    target = frame[TARGET_COLUMN].astype(int)
    x_train, x_test, y_train, y_test = train_test_split(
        features,
        target,
        test_size=0.20,
        random_state=RANDOM_STATE,
        stratify=target,
    )

    candidates = {
        "logistic_regression": LogisticRegression(
            max_iter=1000, random_state=RANDOM_STATE
        ),
        "gaussian_nb": GaussianNB(),
        "knn": KNeighborsClassifier(n_neighbors=15),
    }
    cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=RANDOM_STATE)
    cv_scores = {}
    for name, classifier in candidates.items():
        candidate_pipeline = make_pipeline(classifier)
        scores = cross_val_score(
            candidate_pipeline, x_train, y_train, cv=cv, scoring="f1"
        )
        cv_scores[name] = {
            "mean_f1": float(scores.mean()),
            "std_f1": float(scores.std()),
        }

    selected_name = max(cv_scores, key=lambda name: cv_scores[name]["mean_f1"])
    selected_pipeline = make_pipeline(candidates[selected_name])
    selected_pipeline.fit(x_train, y_train)

    predictions = selected_pipeline.predict(x_test)
    probabilities = selected_pipeline.predict_proba(x_test)[:, 1]
    metrics = {
        "dataset": "synthetic development data",
        "rows": int(len(frame)),
        "features": FEATURE_COLUMNS,
        "selected_model": selected_name,
        "cross_validation_f1": cv_scores,
        "test": {
            "accuracy": float(accuracy_score(y_test, predictions)),
            "precision": float(precision_score(y_test, predictions, zero_division=0)),
            "recall": float(recall_score(y_test, predictions, zero_division=0)),
            "f1": float(f1_score(y_test, predictions, zero_division=0)),
            "roc_auc": float(roc_auc_score(y_test, probabilities)),
            "confusion_matrix": confusion_matrix(y_test, predictions).tolist(),
            "classification_report": classification_report(
                y_test, predictions, output_dict=True, zero_division=0
            ),
        },
    }

    MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)
    METRICS_PATH.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(selected_pipeline, MODEL_PATH)
    METRICS_PATH.write_text(json.dumps(metrics, indent=2), encoding="utf-8")

    print(f"Selected model: {selected_name}")
    print(json.dumps(metrics["test"], indent=2))
    print(f"Saved pipeline to {MODEL_PATH}")


if __name__ == "__main__":
    main()
