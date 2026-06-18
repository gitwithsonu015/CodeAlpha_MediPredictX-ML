import React from 'react'

interface DiabetesData {
  pregnancies: number;
  glucose: number;
  blood_pressure: number;
  skin_thickness: number;
  insulin: number;
  bmi: number;
  dpf: number;
  age: number;
}

export const DiabetesPrediction: React.FC = () => {
  const [formData, setFormData] = React.useState<DiabetesData>({
    pregnancies: 0,
    glucose: 120,
    blood_pressure: 70,
    skin_thickness: 20,
    insulin: 80,
    bmi: 25,
    dpf: 0.5,
    age: 35,
  });

  const [result, setResult] = React.useState<any>(null);
  const [loading, setLoading] = React.useState(false);

  const handleChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    const { name, value } = e.target;
    setFormData(prev => ({
      ...prev,
      [name]: parseFloat(value)
    }));
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setLoading(true);
    try {
      const response = await fetch('/api/predict/diabetes', {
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
      <h2>🩺 Diabetes Prediction</h2>
      <form onSubmit={handleSubmit}>
        <div className="form-row">
          <div className="form-group">
            <label>Pregnancies</label>
            <input type="number" name="pregnancies" value={formData.pregnancies} onChange={handleChange} min="0" max="20" />
          </div>
          <div className="form-group">
            <label>Glucose (mg/dl)</label>
            <input type="number" name="glucose" value={formData.glucose} onChange={handleChange} min="30" max="300" />
          </div>
        </div>

        <div className="form-row">
          <div className="form-group">
            <label>Blood Pressure (mmHg)</label>
            <input type="number" name="blood_pressure" value={formData.blood_pressure} onChange={handleChange} min="0" max="200" />
          </div>
          <div className="form-group">
            <label>Skin Thickness (mm)</label>
            <input type="number" name="skin_thickness" value={formData.skin_thickness} onChange={handleChange} min="0" max="100" />
          </div>
        </div>

        <div className="form-row">
          <div className="form-group">
            <label>Insulin (mu U/ml)</label>
            <input type="number" name="insulin" value={formData.insulin} onChange={handleChange} min="0" max="900" />
          </div>
          <div className="form-group">
            <label>BMI</label>
            <input type="number" name="bmi" value={formData.bmi} onChange={handleChange} step="0.1" min="10" max="70" />
          </div>
        </div>

        <div className="form-row">
          <div className="form-group">
            <label>Diabetes Pedigree Function</label>
            <input type="number" name="dpf" value={formData.dpf} onChange={handleChange} step="0.01" min="0" max="3" />
          </div>
          <div className="form-group">
            <label>Age (years)</label>
            <input type="number" name="age" value={formData.age} onChange={handleChange} min="1" max="120" />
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
              <p>Diabetes Probability: {(result.probability.disease * 100).toFixed(1)}%</p>
              <p>Non-Diabetic Probability: {(result.probability.no_disease * 100).toFixed(1)}%</p>
            </>
          )}
        </div>
      )}
    </div>
  );
};
