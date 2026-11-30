from fastapi import FastAPI, HTTPException, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from pydantic import BaseModel
import jwt
from datetime import datetime, timedelta, timezone
from passlib.context import CryptContext

app = FastAPI()
SECRET = "secret123"
users = {}

pwd = CryptContext(schemes=["bcrypt"], deprecated="auto")
security = HTTPBearer()

class User(BaseModel):
    username: str
    password: str

@app.post("/register")
def register(user: User):
    if user.username in users:
        raise HTTPException(400, "Уже существует")
    users[user.username] = pwd.hash(user.password)
    return {"status": "Создан"}

@app.post("/login")
def login(user: User):
    stored_hash = users.get(user.username)
    if not stored_hash or not pwd.verify(user.password, stored_hash):
        raise HTTPException(401, "Неверный логин или пароль")
    
    expire = datetime.now(timezone.utc) + timedelta(minutes=30)
    token = jwt.encode({"sub": user.username, "exp": expire}, SECRET, algorithm="HS256")
    return {"token": token}

@app.get("/protected")
def protected(credentials: HTTPAuthorizationCredentials = Depends(security)):
    try:
        data = jwt.decode(credentials.credentials, SECRET, algorithms=["HS256"])
        return {"message": f"Привет, {data['sub']}!"}
    except Exception:
        raise HTTPException(401, "Некорректный или старый токен")

