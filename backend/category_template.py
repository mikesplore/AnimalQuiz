"""
Template for adding new category API integrations
Copy this template and fill in your API details
"""

# ============================================
# 1. API CONFIGURATION
# ============================================

# Add to main.py imports if needed:
# import additional_library

# Add API keys (remember to add to .env file):
YOUR_CATEGORY_API_KEY = os.getenv("YOUR_CATEGORY_API_KEY", "")

# Add API endpoints:
YOUR_CATEGORY_API = "https://api.example.com/v1"


# ============================================
# 2. DATA FETCHER FUNCTIONS
# ============================================

async def fetch_subcategory1_data():
    """Fetch data for subcategory 1"""
    async with httpx.AsyncClient() as client:
        headers = {"x-api-key": YOUR_CATEGORY_API_KEY} if YOUR_CATEGORY_API_KEY else {}
        
        response = await client.get(
            f"{YOUR_CATEGORY_API}/subcategory1/random",  # Adjust endpoint
            headers=headers
        )
        
        if response.status_code == 200:
            data = response.json()
            
            # Map API response to standard format
            return {
                "image_url": data.get("image", ""),           # Image URL (optional)
                "title": data.get("name", "Item"),            # Main title
                "details": {
                    "field1": data.get("field1", "N/A"),      # Important detail 1
                    "field2": data.get("field2", "N/A"),      # Important detail 2
                    "field3": data.get("field3", "N/A"),      # Important detail 3
                    # Add 3-5 relevant fields that Gemini can use
                },
                "source": "api.example.com"
            }
    return None


async def fetch_subcategory2_data():
    """Fetch data for subcategory 2"""
    async with httpx.AsyncClient() as client:
        # Similar structure as above
        pass


# ============================================
# 3. UPDATE CATEGORY LIST
# ============================================

# In list_categories() function, update your category:
{
    "id": "your_category",
    "name": "Your Category Name",
    "description": "Brief description for users",
    "available": True,          # Change to True when ready
    "coming_soon": False        # Remove this line when available=True
}


# ============================================
# 4. ADD SUBCATEGORIES
# ============================================

# In list_subcategories() function, add to subcategories_map:
"your_category": [
    {"id": "subcategory1", "name": "Subcategory 1 Name"},
    {"id": "subcategory2", "name": "Subcategory 2 Name"},
    {"id": "subcategory3", "name": "Subcategory 3 Name"},
    {"id": "random", "name": "Random"}  # Always include random option
]


# ============================================
# 5. INTEGRATE IN QUIZ GENERATION
# ============================================

# In generate_quiz() function, add after other categories:
elif request.category == "your_category":
    if subcategory == "subcategory1":
        data = await fetch_subcategory1_data()
    elif subcategory == "subcategory2":
        data = await fetch_subcategory2_data()
    elif subcategory == "subcategory3":
        data = await fetch_subcategory3_data()
    else:
        raise HTTPException(status_code=400, detail="Invalid subcategory")
    
    if not data:
        raise HTTPException(status_code=500, detail="Failed to fetch data")
    
    # Convert to standard quiz data format
    quiz_data = {
        "image_url": data.get("image_url", ""),
        "title": data.get("title", "Item"),
        "details": data.get("details", {}),
        "source": data.get("source", "")
    }


# ============================================
# 6. UPDATE PREVIEW ENDPOINT
# ============================================

# In get_preview_data() function, add:
elif category == "your_category":
    if subcategory == "random":
        subcategory = random.choice(["subcategory1", "subcategory2", "subcategory3"])
    
    if subcategory == "subcategory1":
        data = await fetch_subcategory1_data()
    elif subcategory == "subcategory2":
        data = await fetch_subcategory2_data()
    elif subcategory == "subcategory3":
        data = await fetch_subcategory3_data()
    else:
        raise HTTPException(status_code=400, detail="Invalid subcategory")


# ============================================
# 7. ENVIRONMENT VARIABLES
# ============================================

# Add to backend/.env file:
"""
YOUR_CATEGORY_API_KEY=your_api_key_here
"""


# ============================================
# 8. TESTING CHECKLIST
# ============================================

"""
[ ] API fetcher returns correct data format
[ ] Category appears in /categories/list
[ ] Subcategories appear in /categories/{category}/subcategories
[ ] Quiz generation works with POST /quiz/generate
[ ] Preview endpoint works
[ ] Frontend displays category card
[ ] Quiz questions generate correctly with Gemini
[ ] Images display properly (if applicable)
"""


# ============================================
# EXAMPLE: SPORTS CATEGORY
# ============================================

"""
# 1. Configuration
FOOTBALL_API_KEY = os.getenv("FOOTBALL_API_KEY", "")
FOOTBALL_API = "https://api.football-data.org/v4"

# 2. Fetcher
async def fetch_football_player():
    async with httpx.AsyncClient() as client:
        headers = {"X-Auth-Token": FOOTBALL_API_KEY}
        response = await client.get(f"{FOOTBALL_API}/players/123")
        
        if response.status_code == 200:
            data = response.json()
            return {
                "image_url": data.get("photo", ""),
                "title": data.get("name", "Player"),
                "details": {
                    "position": data.get("position"),
                    "team": data.get("currentTeam", {}).get("name"),
                    "nationality": data.get("nationality"),
                    "age": data.get("dateOfBirth")
                },
                "source": "football-data.org"
            }
    return None

# 3-6. Follow template above
"""
