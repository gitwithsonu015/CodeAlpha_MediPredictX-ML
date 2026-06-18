# Dataset placement

Create these files under `data/`.

## Heart Disease
- Expected file: `heart.csv` (or update path in config)

## Diabetes
- Expected file: `diabetes.csv`

## Breast Cancer
- Expected file: `breast_cancer.csv`

The project code will attempt to load:
- `data/heart.csv`
- `data/diabetes.csv`
- `data/breast_cancer.csv`

If your column names differ, edit `src/datasets.py` mapping section.

