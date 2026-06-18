# MediPredictX-ML

Medical disease prediction (Heart Disease, Diabetes, Breast Cancer) using classical ML classifiers.

## Datasets
- **Heart Disease** (UCI)
- **Diabetes** (UCI)
- **Breast Cancer** (UCI)

> NOTE: This repo expects you to put datasets locally (CSV files). See `data/README_DATASETS.md`.

## Models
- Logistic Regression
- SVM
- Random Forest
- XGBoost

## Project Structure
- `data/` - dataset files
- `src/` - preprocessing + training code
- `reports/` - evaluation outputs
- `artifacts/` - saved models
- `frontend/` - React web interface
- `app.py` - Flask API backend

## Quick Start

### 1) Backend Setup
```bash
# Create venv & install deps
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt

# Run training for all datasets
python src/train_all.py

# Start API server
python app.py
```

API will be available at `http://localhost:5000`

### 2) Frontend Setup
```bash
cd frontend
npm install
npm run dev
```

Frontend will be available at `http://localhost:3000`

## Features

✨ **Full-Stack Application**
- Backend: Flask REST API with trained ML models
- Frontend: Modern React UI with real-time predictions
- Support for 3 disease types with multiple diagnostic parameters
- Beautiful gradient UI with responsive design

## Testing the Application

### 🫀 Heart Disease Prediction Testing
Fill in the form with these sample values:

| Field | Value | Range |
|-------|-------|-------|
| Age (years) | 50 | 1-120 |
| Sex | Female / Male | 0-1 |
| Chest Pain Type | 0 | 0-3 |
| Resting BP (mmHg) | 120 | 80-200 |
| Cholesterol (mg/dl) | 200 | 100-600 |
| Fasting Blood Sugar | 0 | 0-1 |
| Resting ECG | 0 | 0-2 |
| Max Heart Rate | 150 | 60-220 |
| Exercise Induced Angina | 0 | 0-1 |
| ST Depression | 0 | 0-10 |
| Slope | 0 | 0-2 |
| Vessels | 0 | 0-4 |
| Thalassemia | 0 | 0-3 |

**Expected Output:** Risk Level (Low/High) with probability percentages

---

### 🩺 Diabetes Prediction Testing
Fill in the form with these sample values:

| Field | Value | Range |
|-------|-------|-------|
| Pregnancies | 2 | 0-20 |
| Glucose (mg/dl) | 120 | 30-300 |
| Blood Pressure (mmHg) | 80 | 0-200 |
| Skin Thickness (mm) | 25 | 0-100 |
| Insulin (mu U/ml) | 85 | 0-900 |
| BMI | 27.5 | 10-70 |
| Diabetes Pedigree Function | 0.5 | 0-3 |
| Age (years) | 35 | 1-120 |

**Expected Output:** Risk Level (Low/High) with probability percentages

---

### 🔬 Breast Cancer Prediction Testing
Expand each section and fill in sample values (30 features total):

**Mean Features (10 fields):**
- mean_radius: 13.5
- mean_texture: 20
- mean_perimeter: 85
- mean_area: 550
- mean_smoothness: 0.1
- mean_compactness: 0.15
- mean_concavity: 0.1
- mean_concave_points: 0.05
- mean_symmetry: 0.2
- mean_fractal_dimension: 0.06

**Error Features (10 fields):**
- All error fields: 0-2 range

**Worst Features (10 fields):**
- worst_radius: 15-25 range
- worst_texture: 20-35 range
- Other features: 0-1 range

**Expected Output:** Risk Level (Benign/Malignant) with probability percentages

---

## Outputs
- `artifacts/` - model files (optional)
- `reports/` - metrics (accuracy, confusion matrix, classification report)

## API Endpoints

See [frontend/README.md](frontend/README.md) for detailed API documentation.

## Disclaimer

⚠️ This tool is for **educational purposes only**. Do not use for real medical diagnosis. Always consult healthcare professionals.

