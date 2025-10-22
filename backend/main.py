"""
Multi-Category Quiz Backend API
FastAPI server that integrates various category APIs and Gemini for quiz generation
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional, Dict, Any
import httpx
import os
import json
from dotenv import load_dotenv
import random

load_dotenv()

app = FastAPI(title="Multi-Category Quiz API")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# API Keys from environment
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
DOG_API_KEY = os.getenv("DOG_API_KEY", "")
CAT_API_KEY = os.getenv("CAT_API_KEY", "")

# API Endpoints
GEMINI_ENDPOINT = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent?key={GEMINI_API_KEY}"

# Animals APIs
DOG_API = "https://api.thedogapi.com/v1"
CAT_API = "https://api.thecatapi.com/v1"
FOX_API = "https://randomfox.ca"
ANIMAL_FACTS_API = "https://meowfacts.herokuapp.com"

# Food & Drink APIs
MEAL_API = "https://www.themealdb.com/api/json/v1/1"

# Geography APIs
COUNTRIES_API = "https://restcountries.com/v3.1"

# Trivia APIs
TRIVIA_API = "https://opentdb.com"


# Models
class QuizQuestion(BaseModel):
    question: str
    choices: List[str]
    correct_index: int
    explanation: str
    difficulty: str
    image_url: Optional[str] = None
    animal_name: Optional[str] = None


class QuizRequest(BaseModel):
    category: str  # "animals", "sports", "geography", etc.
    subcategory: str  # "dog", "cat", "fox", "football", "countries", etc.
    num_questions: int = 5
    mode: str = "facts"  # "facts" or "identify"


class QuizData(BaseModel):
    image_url: Optional[str] = None
    title: str
    details: Dict[str, Any]
    source: str


# Helper functions
async def fetch_dog_data():
    """Fetch dog image and breed info from The Dog API"""
    async with httpx.AsyncClient() as client:
        headers = {"x-api-key": DOG_API_KEY} if DOG_API_KEY else {}
        
        # Get random dog image with breed info
        response = await client.get(
            f"{DOG_API}/images/search",
            params={"has_breeds": 1, "limit": 1},
            headers=headers
        )
        
        if response.status_code == 200:
            data = response.json()[0]
            breed_info = data.get("breeds", [{}])[0]
            
            return {
                "image_url": data.get("url", ""),
                "breed": breed_info.get("name", "Dog"),
                "temperament": breed_info.get("temperament", ""),
                "bred_for": breed_info.get("bred_for", ""),
                "life_span": breed_info.get("life_span", ""),
                "source": "thedogapi.com"
            }
    return None


async def fetch_cat_data():
    """Fetch cat image and breed info from The Cat API"""
    async with httpx.AsyncClient() as client:
        headers = {"x-api-key": CAT_API_KEY} if CAT_API_KEY else {}
        
        response = await client.get(
            f"{CAT_API}/images/search",
            params={"has_breeds": 1, "limit": 1},
            headers=headers
        )
        
        if response.status_code == 200:
            data = response.json()[0]
            breed_info = data.get("breeds", [{}])[0]
            
            return {
                "image_url": data.get("url", ""),
                "breed": breed_info.get("name", "Cat"),
                "temperament": breed_info.get("temperament", ""),
                "description": breed_info.get("description", ""),
                "life_span": breed_info.get("life_span", ""),
                "source": "thecatapi.com"
            }
    return None


async def fetch_fox_data():
    """Fetch fox image from RandomFox API"""
    async with httpx.AsyncClient() as client:
        response = await client.get(f"{FOX_API}/floof/")
        
        if response.status_code == 200:
            data = response.json()
            return {
                "image_url": data.get("image", ""),
                "breed": "Red Fox",
                "temperament": "Wild, clever, adaptable",
                "description": "Foxes are small to medium-sized omnivorous mammals.",
                "source": "randomfox.ca"
            }
    return None


async def fetch_animal_fact():
    """Fetch a random animal fact"""
    async with httpx.AsyncClient() as client:
        try:
            response = await client.get(f"{ANIMAL_FACTS_API}/")
            if response.status_code == 200:
                data = response.json()
                return data.get("data", [""])[0]
        except:
            return None
    return None


# ============================================
# FOOD & DRINK DATA FETCHERS
# ============================================

async def fetch_random_meal():
    """Fetch random meal from TheMealDB - FREE, NO API KEY NEEDED"""
    async with httpx.AsyncClient() as client:
        response = await client.get(f"{MEAL_API}/random.php")
        
        if response.status_code == 200:
            data = response.json()
            if data.get("meals"):
                meal = data["meals"][0]
                
                # Extract ingredients
                ingredients = []
                for i in range(1, 21):
                    ingredient = meal.get(f"strIngredient{i}")
                    if ingredient and ingredient.strip():
                        ingredients.append(ingredient)
                
                return {
                    "image_url": meal.get("strMealThumb", ""),
                    "title": meal.get("strMeal", "Meal"),
                    "details": {
                        "category": meal.get("strCategory", ""),
                        "area": meal.get("strArea", ""),
                        "instructions": meal.get("strInstructions", "")[:200],
                        "tags": meal.get("strTags", ""),
                        "ingredients": ", ".join(ingredients[:5])
                    },
                    "source": "themealdb.com"
                }
    return None


async def fetch_meal_by_category(category="Seafood"):
    """Fetch meal by category from TheMealDB"""
    async with httpx.AsyncClient() as client:
        # First get meals by category
        response = await client.get(f"{MEAL_API}/filter.php?c={category}")
        
        if response.status_code == 200:
            data = response.json()
            if data.get("meals"):
                # Pick random meal from category
                meal_preview = random.choice(data["meals"])
                meal_id = meal_preview["idMeal"]
                
                # Get full meal details
                detail_response = await client.get(f"{MEAL_API}/lookup.php?i={meal_id}")
                if detail_response.status_code == 200:
                    detail_data = detail_response.json()
                    if detail_data.get("meals"):
                        meal = detail_data["meals"][0]
                        
                        ingredients = []
                        for i in range(1, 21):
                            ingredient = meal.get(f"strIngredient{i}")
                            if ingredient and ingredient.strip():
                                ingredients.append(ingredient)
                        
                        return {
                            "image_url": meal.get("strMealThumb", ""),
                            "title": meal.get("strMeal", "Meal"),
                            "details": {
                                "category": meal.get("strCategory", ""),
                                "area": meal.get("strArea", ""),
                                "instructions": meal.get("strInstructions", "")[:200],
                                "tags": meal.get("strTags", ""),
                                "ingredients": ", ".join(ingredients[:5])
                            },
                            "source": "themealdb.com"
                        }
    return None


# ============================================
# GEOGRAPHY DATA FETCHERS
# ============================================

async def fetch_random_country():
    """Fetch random country from REST Countries - FREE, NO API KEY NEEDED"""
    async with httpx.AsyncClient() as client:
        # Get all countries first
        response = await client.get(f"{COUNTRIES_API}/all")
        
        if response.status_code == 200:
            countries = response.json()
            country = random.choice(countries)
            
            return {
                "image_url": country.get("flags", {}).get("png", ""),
                "title": country.get("name", {}).get("common", "Country"),
                "details": {
                    "capital": ", ".join(country.get("capital", ["N/A"])),
                    "region": country.get("region", ""),
                    "subregion": country.get("subregion", ""),
                    "population": f"{country.get('population', 0):,}",
                    "languages": ", ".join(country.get("languages", {}).values()) if country.get("languages") else "N/A",
                    "currencies": ", ".join([v.get("name", "") for v in country.get("currencies", {}).values()]) if country.get("currencies") else "N/A"
                },
                "source": "restcountries.com"
            }
    return None


async def fetch_country_by_region(region="Europe"):
    """Fetch country by region"""
    async with httpx.AsyncClient() as client:
        response = await client.get(f"{COUNTRIES_API}/region/{region}")
        
        if response.status_code == 200:
            countries = response.json()
            country = random.choice(countries)
            
            return {
                "image_url": country.get("flags", {}).get("png", ""),
                "title": country.get("name", {}).get("common", "Country"),
                "details": {
                    "capital": ", ".join(country.get("capital", ["N/A"])),
                    "region": country.get("region", ""),
                    "subregion": country.get("subregion", ""),
                    "population": f"{country.get('population', 0):,}",
                    "languages": ", ".join(country.get("languages", {}).values()) if country.get("languages") else "N/A"
                },
                "source": "restcountries.com"
            }
    return None


# ============================================
# TRIVIA DATA FETCHERS
# ============================================

async def fetch_trivia_question():
    """Fetch trivia question from Open Trivia DB - FREE, NO API KEY NEEDED"""
    async with httpx.AsyncClient() as client:
        response = await client.get(f"{TRIVIA_API}/api.php?amount=1&type=multiple")
        
        if response.status_code == 200:
            data = response.json()
            if data.get("results"):
                question = data["results"][0]
                
                return {
                    "image_url": "",  # Trivia doesn't have images
                    "title": question.get("question", "Trivia Question"),
                    "details": {
                        "category": question.get("category", ""),
                        "difficulty": question.get("difficulty", ""),
                        "correct_answer": question.get("correct_answer", ""),
                        "type": "Multiple Choice"
                    },
                    "source": "opentdb.com"
                }
    return None


async def generate_quiz_with_gemini(quiz_data: Dict[str, Any], category: str, mode: str = "facts"):
    """Generate quiz questions using Gemini API"""
    
    if not GEMINI_API_KEY:
        raise HTTPException(status_code=500, detail="Gemini API key not configured")
    
    # Build context information dynamically
    context_info = f"Title: {quiz_data.get('title', 'Unknown')}\n"
    for key, value in quiz_data.get('details', {}).items():
        if value and value != 'N/A':
            context_info += f"- {key.replace('_', ' ').title()}: {value}\n"
    
    # Prepare the prompt based on mode and category
    if mode == "identify":
        if category == "animals":
            question_type = "identify the animal breed"
            prompt = f"""Generate a multiple-choice question to {question_type} from the image.

Information:
{context_info}

Create a question asking the user to identify the breed. Generate 3 plausible but incorrect breed options along with the correct one.

Return ONLY a valid JSON object with this exact structure (no markdown, no extra text):
{{
  "question": "What breed is shown in the image?",
  "choices": ["option1", "option2", "option3", "option4"],
  "correct_index": 0,
  "explanation": "Brief explanation about the breed",
  "difficulty": "medium"
}}"""
        else:
            question_type = "identify this item"
            prompt = f"""Generate a multiple-choice question to {question_type} from the image.

Information:
{context_info}

Create a question asking the user to identify what is shown. Generate 3 plausible but incorrect options along with the correct one.

Return ONLY a valid JSON object with this exact structure (no markdown, no extra text):
{{
  "question": "What is shown in the image?",
  "choices": ["option1", "option2", "option3", "option4"],
  "correct_index": 0,
  "explanation": "Brief explanation",
  "difficulty": "medium"
}}"""
    else:  # facts mode
        prompt = f"""Generate an educational multiple-choice question about this topic.

Category: {category.title()}
Information:
{context_info}

Create an interesting educational question about this topic's characteristics, facts, or details. Make it engaging and informative.

Return ONLY a valid JSON object with this exact structure (no markdown, no extra text):
{{
  "question": "Your question here?",
  "choices": ["option1", "option2", "option3", "option4"],
  "correct_index": 0,
  "explanation": "Brief explanation of the correct answer",
  "difficulty": "medium"
}}"""

    try:
        async with httpx.AsyncClient(timeout=30.0) as client:
            payload = {
                "contents": [{
                    "parts": [{
                        "text": prompt
                    }]
                }],
                "generationConfig": {
                    "temperature": 0.7,
                    "maxOutputTokens": 500,
                }
            }
            
            response = await client.post(
                GEMINI_ENDPOINT,
                json=payload
            )
            
            if response.status_code == 200:
                result = response.json()
                
                # Extract the generated text
                generated_text = result["candidates"][0]["content"]["parts"][0]["text"]
                
                # Clean up markdown code blocks if present
                generated_text = generated_text.strip()
                if generated_text.startswith("```json"):
                    generated_text = generated_text[7:]
                if generated_text.startswith("```"):
                    generated_text = generated_text[3:]
                if generated_text.endswith("```"):
                    generated_text = generated_text[:-3]
                generated_text = generated_text.strip()
                
                # Parse the JSON response from Gemini
                question_data = json.loads(generated_text)
                
                # Add image URL and title from the original quiz_data
                question_data["image_url"] = quiz_data.get("image_url", "")
                question_data["item_name"] = quiz_data.get("title", "Item")
                
                return question_data
            else:
                raise HTTPException(
                    status_code=response.status_code,
                    detail=f"Gemini API error: {response.text}"
                )
                
    except json.JSONDecodeError as e:
        raise HTTPException(
            status_code=500,
            detail=f"Failed to parse Gemini response as JSON: {str(e)}"
        )
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error calling Gemini API: {str(e)}"
        )


# Endpoints
@app.get("/")
def read_root():
    return {
        "message": "Multi-Category Quiz API",
        "version": "2.0.0",
        "endpoints": [
            "/categories/list",
            "/categories/{category}/subcategories",
            "/quiz/generate",
            "/health"
        ]
    }


@app.get("/health")
def health_check():
    return {"status": "healthy", "gemini_configured": bool(GEMINI_API_KEY)}


@app.get("/categories/list")
def list_categories():
    """List all available quiz categories"""
    return {
        "categories": [
            {
                "id": "animals",
                "name": "Animals",
                "description": "Test your knowledge about amazing animals",
                "available": True
            },
            {
                "id": "food",
                "name": "Food & Recipes",
                "description": "Discover delicious recipes from around the world",
                "available": True
            },
            {
                "id": "geography",
                "name": "Geography",
                "description": "Explore countries, capitals, and flags",
                "available": True
            },
            {
                "id": "trivia",
                "name": "General Trivia",
                "description": "Test your general knowledge",
                "available": True
            }
        ]
    }


@app.get("/categories/{category}/subcategories")
def list_subcategories(category: str):
    """List available subcategories for a specific category"""
    
    # Category-specific subcategories
    subcategories_map = {
        "animals": [
            {"id": "dog", "name": "Dogs"},
            {"id": "cat", "name": "Cats"},
            {"id": "fox", "name": "Foxes"},
            {"id": "random", "name": "Random Animal"}
        ],
        "food": [
            {"id": "seafood", "name": "Seafood"},
            {"id": "dessert", "name": "Desserts"},
            {"id": "vegetarian", "name": "Vegetarian"},
            {"id": "pasta", "name": "Pasta"},
            {"id": "random", "name": "Random Recipe"}
        ],
        "geography": [
            {"id": "europe", "name": "Europe"},
            {"id": "asia", "name": "Asia"},
            {"id": "africa", "name": "Africa"},
            {"id": "americas", "name": "Americas"},
            {"id": "random", "name": "Random Country"}
        ],
        "trivia": [
            {"id": "general", "name": "General Knowledge"},
            {"id": "random", "name": "Random Trivia"}
        ]
    }
    
    if category not in subcategories_map:
        raise HTTPException(status_code=404, detail="Category not found")
    
    return {"subcategories": subcategories_map[category]}


@app.post("/quiz/generate")
async def generate_quiz(request: QuizRequest):
    """Generate a quiz based on the selected category and subcategory"""
    
    questions = []
    
    for _ in range(request.num_questions):
        subcategory = request.subcategory
        
        # Handle random selection within category
        if subcategory == "random":
            if request.category == "animals":
                subcategory = random.choice(["dog", "cat", "fox"])
        
        try:
            # Route to appropriate data fetcher based on category
            if request.category == "animals":
                if subcategory == "dog":
                    data = await fetch_dog_data()
                elif subcategory == "cat":
                    data = await fetch_cat_data()
                elif subcategory == "fox":
                    data = await fetch_fox_data()
                else:
                    raise HTTPException(status_code=400, detail="Invalid animal subcategory")
                
                if not data:
                    raise HTTPException(status_code=500, detail="Failed to fetch data")
                
                # Convert animal data to standard quiz data format
                quiz_data = {
                    "image_url": data.get("image_url", ""),
                    "title": data.get("breed", "Animal"),
                    "details": {
                        "breed": data.get("breed"),
                        "temperament": data.get("temperament"),
                        "description": data.get("description"),
                        "bred_for": data.get("bred_for"),
                        "life_span": data.get("life_span")
                    },
                    "source": data.get("source", "")
                }
            
            elif request.category == "food":
                if subcategory == "random":
                    data = await fetch_random_meal()
                else:
                    # Map subcategory to TheMealDB category
                    category_map = {
                        "seafood": "Seafood",
                        "dessert": "Dessert",
                        "vegetarian": "Vegetarian",
                        "pasta": "Pasta"
                    }
                    data = await fetch_meal_by_category(category_map.get(subcategory, "Seafood"))
                
                if not data:
                    raise HTTPException(status_code=500, detail="Failed to fetch meal data")
                
                quiz_data = data
            
            elif request.category == "geography":
                if subcategory == "random":
                    data = await fetch_random_country()
                else:
                    # Map subcategory to region
                    region_map = {
                        "europe": "Europe",
                        "asia": "Asia",
                        "africa": "Africa",
                        "americas": "Americas"
                    }
                    data = await fetch_country_by_region(region_map.get(subcategory, "Europe"))
                
                if not data:
                    raise HTTPException(status_code=500, detail="Failed to fetch country data")
                
                quiz_data = data
            
            elif request.category == "trivia":
                data = await fetch_trivia_question()
                
                if not data:
                    raise HTTPException(status_code=500, detail="Failed to fetch trivia data")
                
                quiz_data = data
            
            else:
                raise HTTPException(status_code=400, detail="Invalid category")
            
            # Generate quiz question with Gemini
            quiz_question = await generate_quiz_with_gemini(quiz_data, request.category, request.mode)
            questions.append(quiz_question)
            
        except HTTPException:
            raise
        except Exception as e:
            print(f"Error generating question: {str(e)}")
            # Continue with other questions even if one fails
            continue
    
    if not questions:
        raise HTTPException(status_code=500, detail="Failed to generate any questions")
    
    return {
        "questions": questions,
        "total": len(questions),
        "category": request.category,
        "subcategory": request.subcategory,
        "mode": request.mode
    }


@app.get("/preview/{category}/{subcategory}")
async def get_preview_data(category: str, subcategory: str):
    """Fetch preview data for a specific category and subcategory"""
    
    try:
        if category == "animals":
            if subcategory == "random":
                subcategory = random.choice(["dog", "cat", "fox"])
            
            if subcategory == "dog":
                data = await fetch_dog_data()
            elif subcategory == "cat":
                data = await fetch_cat_data()
            elif subcategory == "fox":
                data = await fetch_fox_data()
            else:
                raise HTTPException(status_code=400, detail="Invalid animal subcategory")
        
        elif category == "food":
            if subcategory == "random":
                data = await fetch_random_meal()
            else:
                category_map = {
                    "seafood": "Seafood",
                    "dessert": "Dessert",
                    "vegetarian": "Vegetarian",
                    "pasta": "Pasta"
                }
                data = await fetch_meal_by_category(category_map.get(subcategory, "Seafood"))
        
        elif category == "geography":
            if subcategory == "random":
                data = await fetch_random_country()
            else:
                region_map = {
                    "europe": "Europe",
                    "asia": "Asia",
                    "africa": "Africa",
                    "americas": "Americas"
                }
                data = await fetch_country_by_region(region_map.get(subcategory, "Europe"))
        
        elif category == "trivia":
            data = await fetch_trivia_question()
        
        else:
            raise HTTPException(status_code=400, detail="Invalid category")
        
        if not data:
            raise HTTPException(status_code=500, detail="Failed to fetch data")
        
        return data
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
