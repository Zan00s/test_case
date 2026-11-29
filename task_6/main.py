from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

users = []

class User(BaseModel):
	id: int
	name: str
	email: str
#response_model-?

def user_by_id(user_id: int):
	for user in users:
		if user.id == user_id:
			return user
	raise HTTPException(status_code=404, detail="User not found")

@app.post("/users")
def create_user(user: User):
	users.append(user)
	return user

#Get списка всех Users
@app.get("/users")
def get_users():
	return users

#Get User по id 
@app.get("/users/{user_id}")
def get_user(user_id: int):
	return user_by_id(user_id)

@app.put("/users/{user_id}")
def update_user(user_id: int, new_data: User):
	user = user_by_id(user_id)
	user.name = new_data.name
	user.email = new_data.email
	return user

@app.delete("/users/{user_id}")
def delete_user(user_id: int ):
	user = user_by_id(user_id)
	users.remove(user)
	return{"message": "User deleted"}