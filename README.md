# 🎯 Quiz Master

An interactive, AI-powered multi-category quiz platform built with React, Python (FastAPI), and Google's Gemini API. Test your knowledge across various categories including animals, sports, geography, and more!

![Quiz Master Demo](demo.png)

## ✨ Features

- 🎯 **Multi-Category Quiz System**:
  - **Animals** ✅ - Dogs, Cats, Foxes
  - **Food & Recipes** ✅ - International cuisine from TheMealDB
  - **Geography** ✅ - Countries, capitals, flags from 250+ nations
  - **General Trivia** ✅ - 4,000+ questions from Open Trivia DB
  - **More coming soon!** - Easy to add new categories

- 🎮 **Two Quiz Modes**:
  - **Facts Mode**: Answer educational questions about the topic
  - **Identify Mode**: Guess from images and clues

- 🤖 **AI-Powered Questions**: Questions generated dynamically by Google's Gemini AI
- 🖼️ **Real Images**: Fetched from various public APIs
- 📊 **Score Tracking**: See your performance and review answers
- 🎨 **Modern UI**: Clean, minimalist design with smooth animations
- 🔌 **Modular Architecture**: Easy to add new categories and APIs

## 🏗️ Architecture

```
AnimalQuiz/
├── backend/                    # Python FastAPI server
│   ├── main.py                # API endpoints & category logic
│   ├── requirements.txt
│   └── .env.example
├── frontend/                   # React application
│   ├── src/
│   │   ├── components/
│   │   │   ├── CategorySelection.jsx
│   │   │   ├── StartScreen.jsx
│   │   │   ├── QuizScreen.jsx
│   │   │   └── ResultsScreen.jsx
│   │   ├── App.jsx
│   │   └── main.jsx
│   └── package.json
└── ADDING_CATEGORIES.md       # Guide for adding new categories
```

## 🚀 Getting Started

### Prerequisites

- **Python 3.9+**
- **Node.js 18+** and npm
- **API Keys**:
  - Google Gemini API key (Required) - [Get it here](https://makersuite.google.com/app/apikey)
  - The Dog/Cat API keys (Optional) - [Get Dog API](https://thedogapi.com/signup) | [Get Cat API](https://thecatapi.com/signup)
  - **Note**: Food, Geography, and Trivia categories work without any additional API keys!
  - The Dog API key (Optional - for higher rate limits)
  - The Cat API key (Optional - for higher rate limits)

### 1. Get API Keys

#### Gemini API Key (Required)
1. Go to [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Sign in with your Google account
3. Click "Create API Key"
4. Copy your API key

#### The Dog API (Optional)
1. Visit [TheDogAPI.com](https://thedogapi.com/signup)
2. Sign up for a free account
3. Copy your API key from the dashboard

#### The Cat API (Optional)
1. Visit [TheCatAPI.com](https://thecatapi.com/signup)
2. Sign up for a free account
3. Copy your API key from the dashboard

### 2. Backend Setup

```bash
# Navigate to backend directory
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Linux/Mac:
source venv/bin/activate
# On Windows:
# venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
cp .env.example .env

# Edit .env and add your API keys
nano .env  # or use your preferred editor
```

Add your API keys to `.env`:
```env
GEMINI_API_KEY=your_gemini_api_key_here
DOG_API_KEY=your_dog_api_key_here  # Optional
CAT_API_KEY=your_cat_api_key_here  # Optional
```

### 3. Frontend Setup

```bash
# Open a new terminal
cd frontend

# Install dependencies
npm install
```

### 4. Run the Application

**Terminal 1 - Backend:**
```bash
cd backend
source venv/bin/activate  # On Windows: venv\Scripts\activate
python main.py
```

Backend will start on `http://localhost:8000`

**Terminal 2 - Frontend:**
```bash
cd frontend
npm run dev
```

Frontend will start on `http://localhost:3000`

Open `http://localhost:3000` in your browser!

## 🎮 How to Play

1. **Choose Your Animal**: Select from Dogs, Cats, Foxes, or Random
2. **Select Quiz Mode**:
   - **Facts Mode**: Answer questions about animal facts
   - **Identify Mode**: Guess the breed from images
3. **Set Number of Questions**: Choose 1-10 questions
4. **Start Quiz**: Click "Start Quiz"
5. **Answer Questions**: Select your answer and submit
6. **Review Results**: See your score and review answers

## 🔧 API Endpoints

### Backend API

- `GET /` - API info
- `GET /health` - Health check
- `GET /animals/list` - List available animal types
- `POST /quiz/generate` - Generate quiz questions
  ```json
  {
    "animal_type": "dog",
    "num_questions": 5,
    "mode": "facts"
  }
  ```
- `GET /animal/{animal_type}` - Get single animal data

## 🛠️ Technologies Used

### Backend
- **FastAPI** - Modern Python web framework
- **httpx** - Async HTTP client
- **Google Gemini API** - AI question generation
- **Python 3.9+**

### Frontend
- **React 18** - UI framework
- **Vite** - Build tool
- **Axios** - HTTP client
- **CSS3** - Styling with animations

### APIs
- **Google Gemini API** - Question generation
- **The Dog API** - Dog images and breed info
- **The Cat API** - Cat images and breed info
- **RandomFox API** - Random fox images
- **MeowFacts API** - Animal facts

## 📝 Configuration

### Backend Configuration

Edit `backend/.env`:
```env
GEMINI_API_KEY=your_key_here
DOG_API_KEY=optional_key
CAT_API_KEY=optional_key
```

### Frontend Configuration

The frontend proxies API calls through Vite. Configuration in `vite.config.js`:
```js
server: {
  port: 3000,
  proxy: {
    '/api': 'http://localhost:8000'
  }
}
```

## 🐛 Troubleshooting

### "Gemini API key not configured"
- Make sure you've added `GEMINI_API_KEY` to `backend/.env`
- Restart the backend server

### "Failed to fetch animal data"
- Check your internet connection
- The Dog/Cat APIs work without keys but have lower rate limits
- Try getting API keys for higher limits

### CORS Errors
- Ensure both backend and frontend are running
- Backend should allow origin `http://localhost:3000`

### Port Already in Use
- Change backend port in `backend/main.py`: `uvicorn.run(app, port=8001)`
- Change frontend port in `frontend/vite.config.js`: `port: 3001`

## 📦 Deployment

### Backend Deployment (Example: Render)
1. Push code to GitHub
2. Create new Web Service on Render
3. Set build command: `pip install -r requirements.txt`
4. Set start command: `uvicorn main:app --host 0.0.0.0 --port $PORT`
5. Add environment variables (API keys)

### Frontend Deployment (Example: Vercel)
1. Push code to GitHub
2. Import project on Vercel
3. Set framework preset to Vite
4. Update API endpoint in frontend to your backend URL

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License

This project is open source and available under the MIT License.

## 🙏 Acknowledgments

- Animal images from [The Dog API](https://thedogapi.com), [The Cat API](https://thecatapi.com), and [RandomFox](https://randomfox.ca)
- Questions powered by [Google Gemini AI](https://ai.google.dev/)
- API discovery via [API Vault](https://apivault.dev)

## 📧 Contact

For questions or suggestions, please open an issue on GitHub.

---

Made with ❤️ and 🐾 by using AI and Animal APIs
