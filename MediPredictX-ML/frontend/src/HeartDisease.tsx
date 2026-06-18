import React from 'react'
import './index.css'

interface HeartData {
  age: number;
  sex: number;
  cp: number;
  trestbps: number;
  chol: number;
  fbs: number;
  restecg: number;
  thalach: number;
  exang: number;
  oldpeak: number;
  slope: number;
  ca: number;
  thal: number;
}

export const HeartDiseasePrediction: React.FC = () => {
  const [formData, setFormData] = React.useState<HeartData>({
    age: 50,
    sex: 0,
    cp: 0,
    trestbps: 120,
    chol: 200,
    fbs: 0,
    restecg: 0,
    thalach: 150,
    exang: 0,
    oldpeak: 0,
    slope: 0,
    ca: 0,
    thal: 0,
  });

  const [result, setResult] = React.useState<any>(null);
  const [loading, setLoading] = React.useState(false);

  const handleChange = (e: React.ChangeEvent<HTMLInputElement | HTMLSelectElement>) => {
    const { name, value } = e.target;
    setFormData(prev => ({
      ...prev,
      [name]: name === 'sex' ? parseInt(value) : parseFloat(value)
    }));
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setLoading(true);
    try {
      const response = await fetch('/api/predict/heart', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(formData)
      });
      const data = await response.json();
      setResult(data);
    } catch (error) {
      setResult({ error: 'Failed to get prediction' });
    }
    setLoading(false);
  };

  return (
    <div className="form-container">
      <h2>🫀 Heart Disease Prediction</h2>
      <form onSubmit={handleSubmit}>
        <div className="form-row">
          <div className="form-group">
            <label>Age (years)</label>
            <input type="number" name="age" value={formData.age} onChange={handleChange} min="1" max="120" />
          </div>
          <div className="form-group">
            <label>Sex</label>
            <select name="sex" value={formData.sex} onChange={handleChange}>
              <option value={0}>Female</option>
              <option value={1}>Male</option>
            </select>
          </div>
        </div>

        <div className="form-row">
          <div className="form-group">
            <label>Chest Pain Type (0-3)</label>
            <input type="number" name="cp" value={formData.cp} onChange={handleChange} min="0" max="3" />
          </div>
          <div className="form-group">
            <label>Resting BP (mmHg)</label>
            <input type="number" name="trestbps" value={formData.trestbps} onChange={handleChange} min="80" max="200" />
          </div>
        </div>

        <div className="form-row">
          <div className="form-group">
            <label>Cholesterol (mg/dl)</label>
            <input type="number" name="chol" value={formData.chol} onChange={handleChange} min="100" max="600" />
          </div>
          <div className="form-group">
            <label>Max Heart Rate</label>
            <input type="number" name="thalach" value={formData.thalach} onChange={handleChange} min="60" max="220" />
          </div>
        </div>

        <div className="form-row">
          <div className="form-group">
            <label>ST Depression</label>
            <input type="number" name="oldpeak" value={formData.oldpeak} onChange={handleChange} step="0.1" min="0" max="10" />
          </div>
          <div className="form-group">
            <label>Slope (0-2)</label>
            <input type="number" name="slope" value={formData.slope} onChange={handleChange} min="0" max="2" />
          </div>
        </div>

        <button type="submit" disabled={loading}>{loading ? 'Predicting...' : 'Predict Risk'}</button>
      </form>

      {result && (
        <div className={`result ${result.risk === 'High' ? 'high-risk' : 'low-risk'}`}>
          {result.error ? (
            <p className="error">{result.error}</p>
          ) : (
            <>
              <h3>Prediction Result</h3>
              <p className="risk-label">Risk Level: <strong>{result.risk}</strong></p>
              <p>Disease Probability: {(result.probability.disease * 100).toFixed(1)}%</p>
              <p>Healthy Probability: {(result.probability.no_disease * 100).toFixed(1)}%</p>
            </>
          )}
        </div>
      )}
    </div>
  );
};
