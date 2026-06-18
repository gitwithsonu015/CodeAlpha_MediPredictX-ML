from __future__ import annotations

from dataclasses import dataclass

from xgboost import XGBClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC


@dataclass(frozen=True)
class ModelSpec:
    key: str
    name: str
    estimator: object


def get_model_specs(random_state: int = 42) -> list[ModelSpec]:
    """Return classifier models with reasonable defaults."""
    return [
        ModelSpec(
            key="logreg",
            name="Logistic Regression",
            estimator=LogisticRegression(max_iter=500, random_state=random_state),
        ),
        ModelSpec(
            key="svm",
            name="SVM (RBF)",
            estimator=SVC(kernel="rbf", probability=True, random_state=random_state),
        ),
        ModelSpec(
            key="rf",
            name="Random Forest",
            estimator=RandomForestClassifier(n_estimators=300, random_state=random_state),
        ),
        ModelSpec(
            key="xgb",
            name="XGBoost",
            estimator=XGBClassifier(
                n_estimators=400,
                learning_rate=0.05,
                max_depth=4,
                subsample=0.9,
                colsample_bytree=0.9,
                reg_lambda=1.0,
                eval_metric="logloss",
                random_state=random_state,
            ),
        ),
    ]

