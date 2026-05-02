from certifi import where

from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.responses import HTMLResponse
from typing import Annotated
from sqlalchemy.orm import Session
from database import get_db, engine
from database import Base
from schema import UserCreate, UserResponse,UserUpdate
from sqlalchemy import select
import model

Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.get("/", response_class=HTMLResponse, include_in_schema=False)
@app.get("/posts", response_class=HTMLResponse, include_in_schema=False)


def home():
    return "Hello welcome to the home page!"


@app.post("/users", status_code=status.HTTP_201_CREATED)
def create_user(user: UserCreate, db: Annotated[Session, Depends(get_db)]):
    result= db.execute(select(model.UserData).where(user.username == model.UserData.username))
    existing_user= result.scalars().first()
    if existing_user:
        raise HTTPException(status_code= status.HTTP_400_BAD_REQUEST, detail="Username already exists")
    
    new_user= model.UserData(
        username= user.username,
        name= user.name,
        email= user.email,
        image= user.image
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user


@app.get('/users/{user_id}', response_model=UserResponse)
def get_user(user_id: int, db: Annotated[Session, Depends(get_db)]):
    result= db.execute(select(model.UserData).where(user_id == model.UserData.id))
    user= result.scalars().first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    return user


@app.patch('/users/{user_id}', response_model=UserResponse)
def update_user(user_id: int, user_update: UserUpdate, db: Annotated[Session, Depends(get_db)]):
    result= db.execute(select(model.UserData).where(user_id == model.UserData.id))
    user= result.scalars().first()
    if not user:
         raise HTTPException(status_code= status.HTTP_404_NOT_FOUND, detail="User not found")
    update_data= user_update.model_dump(exclude_unset= True)
    for key, value in update_data.items():
        setattr(user, key, value)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


@app.delete("/users/{user_id}",status_code = status.HTTP_204_NO_CONTENT)
def delete_user_data(user_id:int, db: Annotated[Session,Depends(get_db)]):
    result= db.execute(select(model.UserData).where(user_id == model.UserData.id))
    user= result.scalars().first()
    if not user:
        raise HTTPException(status_code= status.HTTP_404_NOT_FOUND, detail="User not found")
    db.delete(user)
    db.commit()

@app.get('/users-all', response_model= list[UserResponse])
def display_all_users(db:Annotated[Session, Depends(get_db)]):
    result = db.execute(select(model.UserData))
    return result.scalars().all()