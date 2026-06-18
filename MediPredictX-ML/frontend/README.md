# MediPredictX Frontend

Modern React + TypeScript web interface for disease prediction using machine learning models.

## Features

- 🫀 **Heart Disease Prediction** - 13 diagnostic parameters
- 🩺 **Diabetes Prediction** - 8 key health metrics  
- 🔬 **Breast Cancer Prediction** - 30 imaging features
- 📊 Real-time probability scores
- 🎨 Beautiful gradient UI with responsive design
- 🔗 API health monitoring

## Setup

### Prerequisites
- Node.js 16+ and npm
- Python 3.8+ with running Flask backend

### Installation

1. **Install frontend dependencies**
```bash
cd frontend
npm install
```

2. **Start development server**
```bash
npm run dev
```

The app will open at `http://localhost:3000`

3. **Build for production**
```bash
npm run build
```

## Backend Setup (Flask API)

1. **Install Python dependencies**
```bash
pip install flask flask-cors
# Or from requirements.txt
pip install -r requirements.txt
```

2. **Update requirements.txt** (add to existing)
```
flask==3.0.0
flask-cors==4.0.0
```

3. **Start Flask API server**
```bash
python app.py
```

The API will run at `http://localhost:5000`

## API Endpoints

### Health Check
```
GET /health
```

### Heart Disease Prediction
```
POST /predict/heart
Content-Type: application/json

{
  "age": 50,
  "sex": 0,
  "cp": 0,
  "trestbps": 120,
  "chol": 200,
  "fbs": 0,
  "restecg": 0,
  "thalach": 150,
  "exang": 0,
  "oldpeak": 0,
  "slope": 0,
  "ca": 0,
  "thal": 0
}
```

### Diabetes Prediction
```
POST /predict/diabetes
Content-Type: application/json

{
  "pregnancies": 0,
  "glucose": 120,
  "blood_pressure": 70,
  "skin_thickness": 20,
  "insulin": 80,
  "bmi": 25,
  "dpf": 0.5,
  "age": 35
}
```

### Breast Cancer Prediction
```
POST /predict/cancer
Content-Type: application/json

{
  "mean_radius": 13.5,
  "mean_texture": 20,
  ... (30 features total)
}
```

## Project Structure

```
frontend/
├── src/
│   ├── App.tsx              # Main app component
│   ├── HeartDisease.tsx     # Heart disease form
│   ├── Diabetes.tsx         # Diabetes form
│   ├── BreastCancer.tsx     # Cancer prediction form
│   ├── index.css            # Styles
│   ├── main.tsx             # React entry point
├── index.html               # HTML template
├── package.json             # Dependencies
├── tsconfig.json            # TypeScript config
├── vite.config.ts           # Vite config
```

## Running Both Frontend and Backend

### Terminal 1 - Backend
```bash
python app.py
```

### Terminal 2 - Frontend
```bash
cd frontend
npm run dev
```

## Disclaimer

⚠️ **This tool is for educational and demonstration purposes only.** It should not be used for real medical diagnosis. Always consult qualified healthcare professionals for medical advice.

## Technologies Used

- **Frontend**: React 18, TypeScript, Vite, Axios
- **Backend**: Flask, scikit-learn, XGBoost
- **Styling**: CSS3 with modern gradients and animations
- **Communication**: REST API with CORS support
