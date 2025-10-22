import { useState, useEffect } from 'react'
import axios from 'axios'

const API_BASE = '/api'

function CategorySelection({ onSelectCategory }) {
  const [categories, setCategories] = useState([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    fetchCategories()
  }, [])

  const fetchCategories = async () => {
    try {
      const response = await axios.get(`${API_BASE}/categories/list`)
      setCategories(response.data.categories)
      setLoading(false)
    } catch (error) {
      console.error('Error fetching categories:', error)
      setLoading(false)
    }
  }

  const handleCategorySelect = (category) => {
    if (!category.available) {
      return
    }
    onSelectCategory(category.id)
  }

  if (loading) {
    return (
      <div className="container">
        <div className="loading">
          <div className="spinner"></div>
          <p>Loading categories...</p>
        </div>
      </div>
    )
  }

  return (
    <div className="container">
      <h1 className="title">Quiz Master</h1>
      <p className="subtitle">Choose a category to start your quiz adventure</p>

      <div className="category-grid">
        {categories.map((category) => (
          <div
            key={category.id}
            className={`category-card ${!category.available ? 'disabled' : ''}`}
            onClick={() => handleCategorySelect(category)}
          >
            <div className="category-content">
              <h3 className="category-name">{category.name}</h3>
              <p className="category-description">{category.description}</p>
              {category.coming_soon && (
                <span className="coming-soon-badge">Coming Soon</span>
              )}
            </div>
          </div>
        ))}
      </div>
    </div>
  )
}

export default CategorySelection
