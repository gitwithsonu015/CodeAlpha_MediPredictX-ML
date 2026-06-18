from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Tuple

import pandas as pd


@dataclass(frozen=True)
class DatasetSpec:
    name: str
    csv_path: str
    target_col: str


def load_dataset(spec: DatasetSpec, data_dir: Path) -> Tuple[pd.DataFrame, pd.Series]:
    """Load dataset from CSV and split X/y."""
    path = data_dir / spec.csv_path
    df = pd.read_csv(path)
    if spec.target_col not in df.columns:
        raise ValueError(
            f"Target column '{spec.target_col}' not found in {spec.name}. "
            f"Available columns: {list(df.columns)}"
        )

    y = df[spec.target_col]
    X = df.drop(columns=[spec.target_col])
    return X, y


def get_default_dataset_specs() -> list[DatasetSpec]:
    """Update target_col and csv_path if your CSV differs."""
    return [
        # Common UCI-style labels; adjust if your dataset uses different columns
        DatasetSpec(name="heart", csv_path="heart.csv", target_col="target"),
        DatasetSpec(name="diabetes", csv_path="diabetes.csv", target_col="Outcome"),
        DatasetSpec(name="breast_cancer", csv_path="breast_cancer.csv", target_col="target"),
    ]

