import React from 'react'

interface CancerData {
  [key: string]: number;
}

const CANCER_FEATURES = [
  'mean_radius', 'mean_texture', 'mean_perimeter', 'mean_area',
  'mean_smoothness', 'mean_compactness', 'mean_concavity',
  'mean_concave_points', 'mean_symmetry', 'mean_fractal_dimension',
  'radius_error', 'texture_error', 'perimeter_error', 'area_error',
  'smoothness_error', 'compactness_error', 'concavity_error',
  'concave_points_error', 'symmetry_error', 'fractal_dimension_error',
  'worst_radius', 'worst_texture', 'worst_perimeter', 'worst_area',
  'worst_smoothness', 'worst_compactness', 'worst_concavity',
  'worst_concave_points', 'worst_symmetry', 'worst_fractal_dimension'
];

export const BreastCancerPrediction: React.FC = () => {
  const [formData, setFormData] = React.useState<CancerData>(
    CANCER_FEATURES.reduce((acc, feature) => ({ ...acc, [feature]: 0 }), {})
  );

  const [result, setResult] = React.useState<any>(null);
  const [loading, setLoading] = React.useState(false);
  const [expandedSection, setExpandedSection] = React.useState('mean');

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
      const response = await fetch('/api/predict/cancer', {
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

  const groupedFeatures = {
    mean: CANCER_FEATURES.filter(f => f.startsWith('mean')),
    error: CANCER_FEATURES.filter(f => f.includes('error')),
    worst: CANCER_FEATURES.filter(f => f.startsWith('worst'))
  };

  const renderFeatureGroup = (groupName: string, features: string[]) => (
    <div key={groupName} className="feature-group">
      <h4 onClick={() => setExpandedSection(expandedSection === groupName ? '' : groupName)}>
        {groupName.toUpperCase()} Features ({features.length}) {expandedSection === groupName ? '▼' : '▶'}
      </h4>
      {expandedSection === groupName && (
        <div className="feature-inputs">
          {features.map(feature => (
            <div key={feature} className="form-group">
              <label>{feature.replace(/_/g, ' ')}</label>
              <input
                type="number"
                name={feature}
                value={formData[feature]}
                onChange={handleChange}
                step="0.1"
                min="0"
              />
            </div>
          ))}
        </div>
      )}
    </div>
  );

  return (
    <div className="form-container">
      <h2>🔬 Breast Cancer Prediction</h2>
      <p className="info-text">Enter the 30 diagnostic features from medical imaging:</p>
      <form onSubmit={handleSubmit}>
        {Object.entries(groupedFeatures).map(([group, features]) => renderFeatureGroup(group, features))}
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
              <p>Malignant Probability: {(result.probability.malignant * 100).toFixed(1)}%</p>
              <p>Benign Probability: {(result.probability.benign * 100).toFixed(1)}%</p>
            </>
          )}
        </div>
      )}
    </div>
  );
};
