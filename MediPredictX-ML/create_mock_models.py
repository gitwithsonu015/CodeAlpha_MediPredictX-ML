"""
Create mock trained models for testing the frontend without real datasets.
This generates dummy sklearn models that can be used for API testing.
"""

import pickle
import os
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
import numpy as np

# Create artifacts directory
os.makedirs('artifacts', exist_ok=True)

# Heart Disease Model (13 features)
heart_model = LogisticRegression(random_state=42)
heart_scaler = StandardScaler()

# Dummy training data for model initialization
X_heart = np.random.randn(100, 13)
y_heart = np.random.randint(0, 2, 100)
heart_scaler.fit(X_heart)
X_heart_scaled = heart_scaler.transform(X_heart)
heart_model.fit(X_heart_scaled, y_heart)

with open('artifacts/heart_disease_model.pkl', 'wb') as f:
    pickle.dump(heart_model, f)
with open('artifacts/heart_disease_scaler.pkl', 'wb') as f:
    pickle.dump(heart_scaler, f)

print("✅ Heart Disease model created")

# Diabetes Model (8 features)
diabetes_model = LogisticRegression(random_state=42)
diabetes_scaler = StandardScaler()

X_diabetes = np.random.randn(100, 8)
y_diabetes = np.random.randint(0, 2, 100)
diabetes_scaler.fit(X_diabetes)
X_diabetes_scaled = diabetes_scaler.transform(X_diabetes)
diabetes_model.fit(X_diabetes_scaled, y_diabetes)

with open('artifacts/diabetes_model.pkl', 'wb') as f:
    pickle.dump(diabetes_model, f)
with open('artifacts/diabetes_scaler.pkl', 'wb') as f:
    pickle.dump(diabetes_scaler, f)

print("✅ Diabetes model created")

# Breast Cancer Model (30 features)
cancer_model = LogisticRegression(random_state=42)
cancer_scaler = StandardScaler()

X_cancer = np.random.randn(100, 30)
y_cancer = np.random.randint(0, 2, 100)
cancer_scaler.fit(X_cancer)
X_cancer_scaled = cancer_scaler.transform(X_cancer)
cancer_model.fit(X_cancer_scaled, y_cancer)

with open('artifacts/breast_cancer_model.pkl', 'wb') as f:
    pickle.dump(cancer_model, f)
with open('artifacts/breast_cancer_scaler.pkl', 'wb') as f:
    pickle.dump(cancer_scaler, f)

print("✅ Breast Cancer model created")

print("\n✨ All mock models created successfully!")
print("   You can now test the frontend at http://localhost:3000")
print("   Models are in artifacts/ folder")
print("\n📝 Note: These are random models for testing only.")
print("   To train real models with accuracy:")
print("   1. Add datasets to data/ folder (see data/README_DATASETS.md)")
print("   2. Run: python src/train_all.py")
