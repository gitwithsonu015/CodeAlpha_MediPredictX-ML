from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Dict, Tuple

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.model_selection import StratifiedKFold, cross_val_predict, train_test_split
from sklearn.pipeline import Pipeline

from .models import get_model_specs
from .preprocess import build_preprocessor


@dataclass(frozen=True)
class EvalResult:
    model_key: str
    accuracy: float
    report_text: str
    cm: list[list[int]]


def evaluate_one_model(X: pd.DataFrame, y: pd.Series, model_key: str, random_state: int = 42):
    model_spec = {m.key: m for m in get_model_specs(random_state=random_state)}[model_key]

    preprocessor = build_preprocessor(X)
    clf = model_spec.estimator

    pipe = Pipeline(steps=[("prep", preprocessor), ("clf", clf)])

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=random_state, stratify=y
    )

    pipe.fit(X_train, y_train)
    y_pred = pipe.predict(X_test)

    acc = accuracy_score(y_test, y_pred)
    report = classification_report(y_test, y_pred)
    cm = confusion_matrix(y_test, y_pred)

    return EvalResult(
        model_key=model_key,
        accuracy=float(acc),
        report_text=report,
        cm=cm.tolist(),
    )


def save_confusion_matrix(cm, classes, out_path: Path, title: str):
    plt.figure(figsize=(6, 5))
    sns.heatmap(cm, annot=True, fmt="d", cmap="Blues", xticklabels=classes, yticklabels=classes)
    plt.ylabel("True")
    plt.xlabel("Pred")
    plt.title(title)
    plt.tight_layout()
    plt.savefig(out_path)
    plt.close()

