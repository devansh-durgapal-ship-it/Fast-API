"""
This module defines the data models for the application using Pydantic."""

from datetime import datetime
from pydantic import BaseModel, ConfigDict, EmailStr, Field

class UserBase(BaseModel):
    name: str | None = Field(default=None, min_length=1, max_length=50)
    username : str = Field(min_length=3, max_length=50)
    email : EmailStr|None  = Field(..., description="The email address of the user")
    image: str | None = Field(default= None, max_length= 255, description="The URL of the user's profile image")

class UserCreate(UserBase):
    pass

class UserResponse(UserBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    image: str | None

class UserUpdate(UserBase):
    pass