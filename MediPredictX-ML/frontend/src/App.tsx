import React from 'react'
import { HeartDiseasePrediction } from './HeartDisease'
import { DiabetesPrediction } from './Diabetes'
import { BreastCancerPrediction } from './BreastCancer'

type TabType = 'heart' | 'diabetes' | 'cancer'

function App() {
  const [activeTab, setActiveTab] = React.useState<TabType>('heart')
  const [apiHealth, setApiHealth] = React.useState(false)

  React.useEffect(() => {
    fetch('/api/health')
      .then(res => res.json())
      .then(data => setApiHealth(data.status === 'ok'))
      .catch(() => setApiHealth(false))
  }, [])

  return (
    <div className="app">
      <header className="header">
        <h1>🏥 MediPredictX</h1>
        <p>Medical Disease Prediction System</p>
        <div className="api-status">
          API Status: <span className={apiHealth ? 'connected' : 'disconnected'}>
            {apiHealth ? '✅ Connected' : '❌ Disconnected'}
          </span>
        </div>
      </header>

      <div className="tabs">
        <button
          className={`tab ${activeTab === 'heart' ? 'active' : ''}`}
          onClick={() => setActiveTab('heart')}
        >
          🫀 Heart Disease
        </button>
        <button
          className={`tab ${activeTab === 'diabetes' ? 'active' : ''}`}
          onClick={() => setActiveTab('diabetes')}
        >
          🩺 Diabetes
        </button>
        <button
          className={`tab ${activeTab === 'cancer' ? 'active' : ''}`}
          onClick={() => setActiveTab('cancer')}
        >
          🔬 Breast Cancer
        </button>
      </div>

      <div className="container">
        {activeTab === 'heart' && <HeartDiseasePrediction />}
        {activeTab === 'diabetes' && <DiabetesPrediction />}
        {activeTab === 'cancer' && <BreastCancerPrediction />}
      </div>

      <footer className="footer">
        <p>Disclaimer: This tool is for educational purposes only. Always consult with healthcare professionals.</p>
      </footer>
    </div>
  )
}

export default App
