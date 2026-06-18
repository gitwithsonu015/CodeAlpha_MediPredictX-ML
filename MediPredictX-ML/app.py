from flask import Flask, request, jsonify
from flask_cors import CORS
import pickle
import os
import numpy as np

app = Flask(__name__)
CORS(app)

# Load models
models = {}
scalers = {}

def load_models():
    """Load trained models from artifacts folder"""
    # Use absolute path
    base_dir = os.path.dirname(os.path.abspath(__file__))
    artifacts_path = os.path.join(base_dir, "artifacts")
    
    print(f"📁 Looking for models in: {artifacts_path}")
    print(f"📁 Artifacts folder exists: {os.path.exists(artifacts_path)}")
    
    diseases = ["heart_disease", "diabetes", "breast_cancer"]
    
    for disease in diseases:
        try:
            model_path = os.path.join(artifacts_path, f"{disease}_model.pkl")
            scaler_path = os.path.join(artifacts_path, f"{disease}_scaler.pkl")
            
            if os.path.exists(model_path):
                with open(model_path, 'rb') as f:
                    models[disease] = pickle.load(f)
                print(f"✅ Loaded {disease} model")
            else:
                print(f"❌ Missing model: {model_path}")
            
            if os.path.exists(scaler_path):
                with open(scaler_path, 'rb') as f:
                    scalers[disease] = pickle.load(f)
                print(f"✅ Loaded {disease} scaler")
            else:
                print(f"❌ Missing scaler: {scaler_path}")
        except Exception as e:
            print(f"❌ Error loading {disease}: {e}")
    
    print(f"📊 Total models loaded: {len(models)}")

load_models()

@app.route('/health', methods=['GET'])
def health():
    return jsonify({"status": "ok", "models_loaded": len(models)})

@app.route('/predict/heart', methods=['POST'])
def predict_heart():
    """
    Heart Disease Prediction
    Expected features: age, sex, cp, trestbps, chol, fbs, restecg, thalach, exang, oldpeak, slope, ca, thal
    """
    try:
        data = request.json
        
        if 'heart_disease' not in models:
            return jsonify({"error": "Model not loaded"}), 400
        
        # Prepare input - order matters!
        features = np.array([[
            data['age'],
            data['sex'],
            data['cp'],
            data['trestbps'],
            data['chol'],
            data['fbs'],
            data['restecg'],
            data['thalach'],
            data['exang'],
            data['oldpeak'],
            data['slope'],
            data['ca'],
            data['thal']
        ]])
        
        # Scale if scaler available
        if 'heart_disease' in scalers:
            features = scalers['heart_disease'].transform(features)
        
        # Predict
        model = models['heart_disease']
        prediction = model.predict(features)[0]
        probability = model.predict_proba(features)[0]
        
        return jsonify({
            "disease": "Heart Disease",
            "prediction": int(prediction),
            "risk": "High" if prediction == 1 else "Low",
            "probability": {
                "no_disease": float(probability[0]),
                "disease": float(probability[1])
            }
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 400

@app.route('/predict/diabetes', methods=['POST'])
def predict_diabetes():
    """
    Diabetes Prediction
    Expected features: pregnancies, glucose, blood_pressure, skin_thickness, insulin, bmi, dpf, age
    """
    try:
        data = request.json
        
        if 'diabetes' not in models:
            return jsonify({"error": "Model not loaded"}), 400
        
        features = np.array([[
            data['pregnancies'],
            data['glucose'],
            data['blood_pressure'],
            data['skin_thickness'],
            data['insulin'],
            data['bmi'],
            data['dpf'],
            data['age']
        ]])
        
        if 'diabetes' in scalers:
            features = scalers['diabetes'].transform(features)
        
        model = models['diabetes']
        prediction = model.predict(features)[0]
        probability = model.predict_proba(features)[0]
        
        return jsonify({
            "disease": "Diabetes",
            "prediction": int(prediction),
            "risk": "High" if prediction == 1 else "Low",
            "probability": {
                "no_disease": float(probability[0]),
                "disease": float(probability[1])
            }
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 400

@app.route('/predict/cancer', methods=['POST'])
def predict_cancer():
    """
    Breast Cancer Prediction
    Expected: 30 features from breast cancer dataset
    """
    try:
        data = request.json
        
        if 'breast_cancer' not in models:
            return jsonify({"error": "Model not loaded"}), 400
        
        # Extract features in correct order
        feature_names = [
            'mean_radius', 'mean_texture', 'mean_perimeter', 'mean_area',
            'mean_smoothness', 'mean_compactness', 'mean_concavity',
            'mean_concave_points', 'mean_symmetry', 'mean_fractal_dimension',
            'radius_error', 'texture_error', 'perimeter_error', 'area_error',
            'smoothness_error', 'compactness_error', 'concavity_error',
            'concave_points_error', 'symmetry_error', 'fractal_dimension_error',
            'worst_radius', 'worst_texture', 'worst_perimeter', 'worst_area',
            'worst_smoothness', 'worst_compactness', 'worst_concavity',
            'worst_concave_points', 'worst_symmetry', 'worst_fractal_dimension'
        ]
        
        features = np.array([[data.get(fname, 0) for fname in feature_names]])
        
        if 'breast_cancer' in scalers:
            features = scalers['breast_cancer'].transform(features)
        
        model = models['breast_cancer']
        prediction = model.predict(features)[0]
        probability = model.predict_proba(features)[0]
        
        return jsonify({
            "disease": "Breast Cancer",
            "prediction": int(prediction),
            "risk": "High" if prediction == 1 else "Low",
            "probability": {
                "benign": float(probability[0]),
                "malignant": float(probability[1])
            }
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 400

if __name__ == '__main__':
    app.run(debug=True, port=5000)
