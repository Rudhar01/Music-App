import uuid

import jwt
from database import get_db
from fastapi.params import Depends

import bcrypt
from fastapi import HTTPException
from models.user import User
from pydantic_schemas.user_create import UserCreate
from fastapi import APIRouter
from pydantic_schemas.user_login import UserLogin
from sqlalchemy.orm import Session

router = APIRouter()

@router.post('/signup' , status_code=201)
def signup_user(user : UserCreate ,db : Session = Depends(get_db)):
    user_db = db.query(User).filter(User.email == user.email).first()
    if user_db:
        raise HTTPException(400 ,'User with this email already exists !')

    hashed_pw = bcrypt.hashpw(user.password.encode(),bcrypt.gensalt())
    user_db = User(id =str(uuid.uuid4()) , name=user.name , email =user.email , password =hashed_pw)

    db.add(user_db)
    db.commit()
    db.refresh(user_db)

    return user_db

@router.post('/login')
def login_user(user : UserLogin , db: Session = Depends(get_db)):
    user_db  = db.query(User).filter(User.email == user.email).first()

    if not user_db:
        raise HTTPException(400 , 'User with this email doesn\'t exist !')

    is_match = bcrypt.checkpw(user.password.encode() , user_db.password)

    if not is_match:
        raise HTTPException(400 , 'Incorrect Password')

    token = jwt.encode({'id' : user_db.id} , "b98dbf5012c1f826944d8a5055a15f8683cfe6b8ed53f84e07e0d5d6fc3b24ac", algorithm= "HS256")

    return {'token' : token , 'user' : user_db}
