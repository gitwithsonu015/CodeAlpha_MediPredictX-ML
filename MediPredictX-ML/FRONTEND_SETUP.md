# Frontend Setup Guide

## Complete Step-by-Step Instructions

### Step 1: Install Python Dependencies (Backend)

```bash
# Activate your Python environment
.venv\Scripts\activate

# Install or update dependencies
pip install -r requirements.txt
```

**New packages added:**
- `flask==3.0.0` - Web framework for API
- `flask-cors==4.0.0` - Enable cross-origin requests

### Step 2: Train Models

```bash
# Make sure you have the datasets in data/ folder
python src/train_all.py
```

This will create trained models in `artifacts/` folder that the API will load.

### Step 3: Start Flask Backend

```bash
python app.py
```

You should see:
```
 * Running on http://127.0.0.1:5000
```

### Step 4: Install Frontend Dependencies

Open a **new terminal** and navigate to frontend folder:

```bash
cd frontend
npm install
```

### Step 5: Start React Development Server

```bash
npm run dev
```

You should see:
```
  VITE v... ready in ... ms

  ➜  Local:   http://localhost:3000/
```

### Step 6: Open Application

Go to **http://localhost:3000** in your browser

## Troubleshooting

### Port Already in Use
If port 5000 or 3000 is already in use:

**For Flask:**
```python
# In app.py, change the last line to:
app.run(debug=True, port=5001)  # Use different port
```

**For React:**
```bash
npm run dev -- --port 3001  # Use different port
```

### API Connection Failed
Make sure:
1. Flask is running at http://localhost:5000
2. Check browser console for errors (F12)
3. Verify CORS is enabled (it is in app.py)

### Models Not Found
If you get "Model not loaded" error:
1. Run `python src/train_all.py` to generate models
2. Check that `artifacts/` folder contains `.pkl` files
3. Restart the Flask server

### Node Modules Issues
```bash
# Clear cache and reinstall
cd frontend
rm -r node_modules
npm install
```

## Production Build

Create an optimized build for deployment:

```bash
cd frontend
npm run build
```

This creates a `dist/` folder with production-ready files.

## API Response Examples

### Successful Prediction
```json
{
  "disease": "Heart Disease",
  "prediction": 0,
  "risk": "Low",
  "probability": {
    "no_disease": 0.85,
    "disease": 0.15
  }
}
```

### Error Response
```json
{
  "error": "Model not loaded"
}
```

## File Structure

```
MediPredictX-ML/
├── app.py                    # Flask API server
├── requirements.txt          # Python dependencies
├── src/                      # ML code
│   ├── train_all.py
│   ├── models.py
│   └── preprocess.py
├── artifacts/                # Trained models (generated)
├── reports/                  # Metrics (generated)
├── frontend/                 # React app
│   ├── src/
│   │   ├── App.tsx          # Main component
│   │   ├── HeartDisease.tsx
│   │   ├── Diabetes.tsx
│   │   ├── BreastCancer.tsx
│   │   ├── main.tsx
│   │   └── index.css
│   ├── index.html
│   ├── package.json
│   └── vite.config.ts
```

## Next Steps

1. ✅ Backend API is ready
2. ✅ Frontend UI is ready
3. Add your datasets to `data/` folder
4. Train models: `python src/train_all.py`
5. Start backend: `python app.py`
6. Start frontend: `npm run dev` (in frontend folder)
7. Open http://localhost:3000

## Support

For any issues, check:
- Network tab in browser DevTools (F12)
- Flask console output
- frontend/README.md for more details
