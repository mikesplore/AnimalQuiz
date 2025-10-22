import { useState, useEffect } from 'react'
import axios from 'axios'

const API_BASE = '/api'

function QuizScreen({ config, onFinish }) {
  const [questions, setQuestions] = useState([])
  const [currentQuestion, setCurrentQuestion] = useState(0)
  const [selectedAnswer, setSelectedAnswer] = useState(null)
  const [showExplanation, setShowExplanation] = useState(false)
  const [score, setScore] = useState(0)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)
  const [userAnswers, setUserAnswers] = useState([])

  useEffect(() => {
    generateQuiz()
  }, [])

  const generateQuiz = async () => {
    try {
      setLoading(true)
      setError(null)
      
      const response = await axios.post(`${API_BASE}/quiz/generate`, config)
      setQuestions(response.data.questions)
      setLoading(false)
    } catch (error) {
      console.error('Error generating quiz:', error)
      setError(error.response?.data?.detail || 'Failed to generate quiz. Please try again.')
      setLoading(false)
    }
  }

  const handleAnswerSelect = (index) => {
    if (showExplanation) return // Prevent changing answer after submission
    setSelectedAnswer(index)
  }

  const handleSubmitAnswer = () => {
    if (selectedAnswer === null) {
      alert('Please select an answer!')
      return
    }

    const isCorrect = selectedAnswer === questions[currentQuestion].correct_index
    
    if (isCorrect) {
      setScore(score + 1)
    }

    setUserAnswers([...userAnswers, {
      question: questions[currentQuestion].question,
      selectedAnswer: questions[currentQuestion].choices[selectedAnswer],
      correctAnswer: questions[currentQuestion].choices[questions[currentQuestion].correct_index],
      isCorrect: isCorrect,
      explanation: questions[currentQuestion].explanation
    }])

    setShowExplanation(true)
  }

  const handleNextQuestion = () => {
    if (currentQuestion < questions.length - 1) {
      setCurrentQuestion(currentQuestion + 1)
      setSelectedAnswer(null)
      setShowExplanation(false)
    } else {
      // Quiz finished
      onFinish({
        score: score,
        total: questions.length,
        percentage: Math.round((score / questions.length) * 100),
        answers: userAnswers,
        config: config
      })
    }
  }

  if (loading) {
    return (
      <div className="container">
        <div className="loading">
          <div className="spinner"></div>
          <p>Generating your quiz...</p>
          <p>This may take a few moments</p>
        </div>
      </div>
    )
  }

  if (error) {
    return (
      <div className="container">
        <div className="error">
          <h2>Oops! Something went wrong</h2>
          <p>{error}</p>
          <button className="btn btn-primary" onClick={() => window.location.reload()}>
            Try Again
          </button>
        </div>
      </div>
    )
  }

  if (questions.length === 0) {
    return (
      <div className="container">
        <div className="error">
          <h2>No questions available</h2>
          <p>Unable to generate quiz questions. Please try again.</p>
          <button className="btn btn-primary" onClick={() => window.location.reload()}>
            Go Back
          </button>
        </div>
      </div>
    )
  }

  const question = questions[currentQuestion]

  return (
    <div className="container quiz-container">
      <div className="quiz-header">
        <div className="progress">
          Question {currentQuestion + 1} of {questions.length}
        </div>
        <div className="score">
          Score: {score}/{questions.length}
        </div>
      </div>

      <div className="question-card">
        <div className="question-left">
          {question.image_url && (
            <img
              src={question.image_url}
              alt={question.animal_name}
              className="animal-image"
            />
          )}
          <h2 className="question-text">{question.question}</h2>
        </div>

        <div className="question-right">
          <div className="choices">
            {question.choices.map((choice, index) => {
              let className = 'choice-btn'
              
              if (showExplanation) {
                if (index === question.correct_index) {
                  className += ' correct'
                } else if (index === selectedAnswer && index !== question.correct_index) {
                  className += ' incorrect'
                }
              } else if (index === selectedAnswer) {
                className += ' selected'
              }

              return (
                <button
                  key={index}
                  className={className}
                  onClick={() => handleAnswerSelect(index)}
                  disabled={showExplanation}
                >
                  {choice}
                </button>
              )
            })}
          </div>

          <div className="quiz-actions">
            {showExplanation && (
              <div className="explanation">
                <h4>
                  {selectedAnswer === question.correct_index ? 'Correct!' : 'Incorrect'}
                </h4>
                <p>{question.explanation}</p>
              </div>
            )}

            {!showExplanation ? (
              <button
                className="btn btn-primary"
                onClick={handleSubmitAnswer}
                disabled={selectedAnswer === null}
              >
                Submit Answer
              </button>
            ) : (
              <button className="btn btn-primary" onClick={handleNextQuestion}>
                {currentQuestion < questions.length - 1 ? 'Next Question' : 'Finish Quiz'}
              </button>
            )}
          </div>
        </div>
      </div>
    </div>
  )
}

export default QuizScreen
