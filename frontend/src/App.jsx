import { useState } from 'react'
import './App.css'
import CategorySelection from './components/CategorySelection'
import StartScreen from './components/StartScreen'
import QuizScreen from './components/QuizScreen'
import ResultsScreen from './components/ResultsScreen'

function App() {
  const [screen, setScreen] = useState('category') // 'category', 'start', 'quiz', 'results'
  const [selectedCategory, setSelectedCategory] = useState(null)
  const [quizConfig, setQuizConfig] = useState(null)
  const [results, setResults] = useState(null)

  const selectCategory = (category) => {
    setSelectedCategory(category)
    setScreen('start')
  }

  const backToCategories = () => {
    setSelectedCategory(null)
    setScreen('category')
  }

  const startQuiz = (config) => {
    setQuizConfig(config)
    setScreen('quiz')
  }

  const finishQuiz = (quizResults) => {
    setResults(quizResults)
    setScreen('results')
  }

  const restartQuiz = () => {
    setQuizConfig(null)
    setResults(null)
    setScreen('category')
  }

  return (
    <div className="App">
      {screen === 'category' && <CategorySelection onSelectCategory={selectCategory} />}
      {screen === 'start' && <StartScreen category={selectedCategory} onStart={startQuiz} onBack={backToCategories} />}
      {screen === 'quiz' && <QuizScreen config={quizConfig} onFinish={finishQuiz} />}
      {screen === 'results' && <ResultsScreen results={results} onRestart={restartQuiz} />}
      <footer className="footer">
        Powered by Gemini API &nbsp;|&nbsp; Developed by Mike
      </footer>
    </div>
  )
}

export default App
