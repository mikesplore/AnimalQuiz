function ResultsScreen({ results, onRestart }) {
  const { score, total, percentage, answers } = results

  const getPerformanceMessage = () => {
    if (percentage >= 90) return 'Outstanding! You\'re an animal expert!'
    if (percentage >= 70) return 'Great job! You know your animals well!'
    if (percentage >= 50) return 'Good effort! Keep learning!'
    return 'Keep practicing! You\'ll improve!'
  }

  const performanceMessage = getPerformanceMessage()

  return (
    <div className="container">
      <div className="results-card">
        <h1 className="title">Quiz Complete</h1>
        
        <div className="score-display">
          {percentage}%
        </div>
        
        <div className="score-label">
          {score} out of {total} correct
        </div>

        <div className="stats">
          <div className="stat-card">
            <div className="stat-value">{score}</div>
            <div className="stat-label">Correct</div>
          </div>
          <div className="stat-card">
            <div className="stat-value">{total - score}</div>
            <div className="stat-label">Incorrect</div>
          </div>
          <div className="stat-card">
            <div className="stat-value">{total}</div>
            <div className="stat-label">Total</div>
          </div>
        </div>

        <div className="performance">
          <h3>{performanceMessage}</h3>
        </div>

        <div className="actions">
          <button className="btn btn-primary" onClick={onRestart}>
            Play Again
          </button>
        </div>

        {answers && answers.length > 0 && (
          <div className="review-section">
            <h2 className="review-title">Review Your Answers</h2>
            {answers.map((answer, index) => (
              <div
                key={index}
                className={`answer-card ${answer.isCorrect ? 'correct' : 'incorrect'}`}
              >
                <h4 className="answer-question">
                  Question {index + 1}: {answer.question}
                </h4>
                <p className="answer-text">
                  <strong>Your Answer:</strong> {answer.selectedAnswer}
                </p>
                {!answer.isCorrect && (
                  <p className="answer-text">
                    <strong>Correct Answer:</strong> {answer.correctAnswer}
                  </p>
                )}
                <p className="answer-explanation">
                  {answer.explanation}
                </p>
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  )
}

export default ResultsScreen
