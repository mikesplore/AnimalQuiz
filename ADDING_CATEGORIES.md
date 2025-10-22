# Adding New Quiz Categories

This guide explains how to add new quiz categories to the application.

## Backend Setup

### 1. Add API Configuration

In `backend/main.py`, add your API keys and endpoints:

```python
# API Keys from environment
NEW_CATEGORY_API_KEY = os.getenv("NEW_CATEGORY_API_KEY", "")

# API Endpoints
NEW_CATEGORY_API = "https://api.example.com/v1"
```

### 2. Create Data Fetcher Function

Add a new async function to fetch data from your API:

```python
async def fetch_new_category_data():
    """Fetch data from New Category API"""
    async with httpx.AsyncClient() as client:
        headers = {"x-api-key": NEW_CATEGORY_API_KEY} if NEW_CATEGORY_API_KEY else {}
        
        response = await client.get(
            f"{NEW_CATEGORY_API}/endpoint",
            headers=headers
        )
        
        if response.status_code == 200:
            data = response.json()
            
            return {
                "image_url": data.get("image_url", ""),
                "title": data.get("name", "Item"),
                "details": {
                    "field1": data.get("field1", ""),
                    "field2": data.get("field2", ""),
                    # Add more relevant fields
                },
                "source": "api.example.com"
            }
    return None
```

### 3. Update Category List

In the `/categories/list` endpoint, change the category status:

```python
{
    "id": "your_category",
    "name": "Your Category",
    "description": "Description of your category",
    "available": True,  # Change from False to True
    "coming_soon": False  # Remove this line
}
```

### 4. Add Subcategories

In the `list_subcategories` function, add your subcategories:

```python
subcategories_map = {
    # ...existing categories...
    "your_category": [
        {"id": "sub1", "name": "Subcategory 1"},
        {"id": "sub2", "name": "Subcategory 2"},
        {"id": "random", "name": "Random"}
    ]
}
```

### 5. Integrate in Quiz Generation

In the `generate_quiz` endpoint, add your category handling:

```python
elif request.category == "your_category":
    if subcategory == "sub1":
        data = await fetch_your_data_sub1()
    elif subcategory == "sub2":
        data = await fetch_your_data_sub2()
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
```

### 6. Add to Preview Endpoint

Update the `get_preview_data` endpoint:

```python
elif category == "your_category":
    if subcategory == "random":
        subcategory = random.choice(["sub1", "sub2"])
    
    if subcategory == "sub1":
        data = await fetch_your_data_sub1()
    # ... handle other subcategories
```

## Environment Variables

Add your API key to `.env`:

```
YOUR_CATEGORY_API_KEY=your_api_key_here
```

## Testing

1. Start the backend: `python main.py`
2. Test the endpoints:
   - `GET /categories/list` - Should show your category
   - `GET /categories/your_category/subcategories` - Should list subcategories
   - `POST /quiz/generate` - Test quiz generation

## Frontend (Automatic)

The frontend automatically adapts to new categories! No changes needed in React components.

## Example: Sports Category

```python
# 1. Add API configuration
SPORTS_API_KEY = os.getenv("SPORTS_API_KEY", "")
SPORTS_API = "https://api.sportsdata.io/v3"

# 2. Create fetcher
async def fetch_football_data():
    async with httpx.AsyncClient() as client:
        response = await client.get(f"{SPORTS_API}/football/players/random")
        if response.status_code == 200:
            data = response.json()
            return {
                "image_url": data.get("photo_url", ""),
                "title": data.get("name", "Player"),
                "details": {
                    "position": data.get("position"),
                    "team": data.get("team"),
                    "goals": data.get("career_goals")
                },
                "source": "sportsdata.io"
            }
    return None

# 3. Update category list (set available: True)
# 4. Add subcategories in subcategories_map
# 5. Add to generate_quiz endpoint
# 6. Add to preview endpoint
```

That's it! Your new category is ready to use.
