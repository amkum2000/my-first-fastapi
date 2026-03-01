from fastapi import FastAPI
from pydantic import BaseModel # Add this to the top imports
from fastapi import FastAPI
from pydantic import BaseModel
from typing import List # Add this to your imports

# 1. Our "Temporary Database" (just a simple Python list)
fake_db = []


# 1. Define what a "User" looks like
class User(BaseModel):
    username: str
    email: str
    age: int
    
    
# 1. Initialize the FastAPI app
app = FastAPI()

# 2. Create the "Home" route
@app.get("/")
def home():
    return {
        "status": "Success",
        "message": "Your FastAPI is officially alive!",
        "owner": "Amit"
    }

# 3. Create a second route to test
@app.get("/test")
def test_page():
    return {"message": "The test route is working too!"}

@app.get("/items/{item_id}")
def read_item(item_id: int, q: str = None):
    return {"item_id": item_id, "query": q}


# 4. Create the POST route
@app.post("/create-user")
def create_new_user(user: User):
 # This adds the user object into our list
    fake_db.append(user) 
    return {"message": "User saved to list!", "total_users": len(fake_db)}

# 3. A GET route to SEE all saved data
@app.get("/all-users")
def get_all_users():
    return {"users": fake_db}