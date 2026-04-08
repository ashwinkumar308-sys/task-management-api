import fastapi
from jose import jwt
from sqlalchemy.orm import Session
from passlib.context import CryptContext
from fastapi.security import OAuth2PasswordRequestForm, OAuth2PasswordBearer
from database import SessionLocal # type: ignore
from models import User # type: ignore
from schemas import UserCreate # type: ignore
import jose
import datetime

router = fastapi.APIRouter()

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# 🔐 JWT CONFIG
SECRET_KEY = "mysecretkey"
ALGORITHM = "HS256"

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")


# 📦 DB Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# 🔐 CREATE TOKEN
def create_access_token(data: dict):
    to_encode = data.copy()
    expire = datetime.datetime.utcnow() + datetime.timedelta(minutes=60)
    to_encode.update({"exp": expire})

    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)


# 👤 GET CURRENT USER
def get_current_user(token: str = fastapi.Depends(oauth2_scheme), db: Session = fastapi.Depends(get_db)):

    try:
        payload = jose.jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        user_id = payload.get("user_id")

        if user_id is None:
            raise fastapi.HTTPException(status_code=401, detail="Invalid token")

    except jose.JWTError:
        raise fastapi.HTTPException(status_code=401, detail="Invalid token")

    user = db.query(User).filter(User.id == user_id).first()
    return user


# 📝 REGISTER
@router.post("/register")
def register(user: UserCreate, db: Session = fastapi.Depends(get_db)):

    existing_user = db.query(User).filter(User.email == user.email).first()

    if existing_user:
        raise fastapi.HTTPException(status_code=400, detail="User already exists")

    hashed_password = pwd_context.hash(user.password)

    new_user = User(email=user.email, password=hashed_password)

    db.add(new_user)
    db.commit()

    return {"message": "User created successfully"}


# 🔑 LOGIN (RETURNS TOKEN)
from fastapi import Depends, HTTPException

@router.post("/login")
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):

    user = db.query(User).filter(User.email == form_data.username).first()

    if not user or not pwd_context.verify(form_data.password, user.password):
        raise HTTPException(status_code=400, detail="Invalid credentials")

    access_token = create_access_token(data={"user_id": user.id})

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }


# 👤 PROFILE (PROTECTED ROUTE)
@router.get("/profile")
def profile(current_user: User = fastapi.Depends(get_current_user)):
    return {
        "message": "Profile accessed",
        "email": current_user.email
    }
