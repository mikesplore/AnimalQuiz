import { useState, useEffect } from 'react'
import axios from 'axios'

const API_BASE = '/api'

function StartScreen({ category, onStart, onBack }) {
  const [subcategories, setSubcategories] = useState([])
  const [selectedSubcategory, setSelectedSubcategory] = useState(null)
  const [mode, setMode] = useState('facts')
  const [numQuestions, setNumQuestions] = useState(5)
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    fetchSubcategories()
  }, [category])

  const fetchSubcategories = async () => {
    try {
      const response = await axios.get(`${API_BASE}/categories/${category}/subcategories`)
      setSubcategories(response.data.subcategories)
      setLoading(false)
    } catch (error) {
      console.error('Error fetching subcategories:', error)
      setLoading(false)
    }
  }

  const handleStart = () => {
    if (!selectedSubcategory) {
      alert('Please select a subcategory!')
      return
    }

    onStart({
      category: category,
      subcategory: selectedSubcategory,
      mode: mode,
      num_questions: numQuestions
    })
  }

  if (loading) {
    return (
      <div className="container">
        <div className="loading">
          <div className="spinner"></div>
          <p>Loading animals...</p>
        </div>
      </div>
    )
  }

  return (
    <div className="container">
      <button className="btn-back" onClick={onBack}>
        ← Back to Categories
      </button>

      <h1 className="title">{category.charAt(0).toUpperCase() + category.slice(1)} Quiz</h1>
      <p className="subtitle">Choose your preference and start the quiz</p>

      <div className="section">
        <h2 className="mode-title">Choose Your Subcategory</h2>
        <div className="animal-grid">
          {subcategories.map((sub) => (
            <div
              key={sub.id}
              className={`animal-card ${selectedSubcategory === sub.id ? 'selected' : ''}`}
              onClick={() => setSelectedSubcategory(sub.id)}
            >
              <div className="animal-name">{sub.name}</div>
            </div>
          ))}
        </div>
      </div>

      <div className="mode-section">
        <h2 className="mode-title">Choose Quiz Mode</h2>
        <div className="mode-buttons">
          <div
            className={`mode-btn ${mode === 'facts' ? 'selected' : ''}`}
            onClick={() => setMode('facts')}
          >
            <h3>Facts Mode</h3>
            <p>Answer questions about animal facts and characteristics</p>
          </div>
          <div
            className={`mode-btn ${mode === 'identify' ? 'selected' : ''}`}
            onClick={() => setMode('identify')}
          >
            <h3>Identify Mode</h3>
            <p>Guess the animal breed from images and clues</p>
          </div>
        </div>
      </div>

      <div className="settings-section">
        <h2 className="mode-title">Settings</h2>
        <div className="question-count">
          <label>Number of Questions:</label>
          <input
            type="number"
            min="1"
            max="10"
            value={numQuestions}
            onChange={(e) => setNumQuestions(parseInt(e.target.value) || 1)}
          />
        </div>
      </div>

      <button
        className="btn btn-primary"
        onClick={handleStart}
        disabled={!selectedSubcategory}
      >
        Start Quiz
      </button>
    </div>
  )
}

export default StartScreen
