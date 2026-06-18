from __future__ import annotations

import json
from pathlib import Path

import pandas as pd

from datasets import get_default_dataset_specs, load_dataset
from train_eval import evaluate_one_model, save_confusion_matrix


def main():
    project_root = Path(__file__).resolve().parents[1]
    data_dir = project_root / "data"
    reports_dir = project_root / "reports"
    artifacts_dir = project_root / "artifacts"

    reports_dir.mkdir(parents=True, exist_ok=True)
    artifacts_dir.mkdir(parents=True, exist_ok=True)

    specs = get_default_dataset_specs()

    all_results = {}

    for spec in specs:
        X, y = load_dataset(spec, data_dir)

        # ensure string/int labels are manageable
        classes = list(pd.Series(y).dropna().unique())
        classes_sorted = sorted(classes)

        dataset_results = {}
        for model_key in ["logreg", "svm", "rf", "xgb"]:
            res = evaluate_one_model(X, y, model_key=model_key)
            dataset_results[model_key] = {
                "accuracy": res.accuracy,
                "classification_report": res.report_text,
                "confusion_matrix": res.cm,
            }

            cm_path = reports_dir / f"{spec.name}_{model_key}_confusion_matrix.png"
            save_confusion_matrix(
                cm=res.cm,
                classes=classes_sorted,
                out_path=cm_path,
                title=f"{spec.name} - {model_key}",
            )

        all_results[spec.name] = dataset_results

        # write per-dataset summary
        (reports_dir / f"{spec.name}_results.json").write_text(
            json.dumps(dataset_results, indent=2)
        )

    # write global summary
    (reports_dir / "all_results.json").write_text(json.dumps(all_results, indent=2))
    print(f"Done. Reports saved to: {reports_dir}")


if __name__ == "__main__":
    main()

