from pydantic import BaseModel, Field

class UserCreate(BaseModel):
    username: str = Field(min_length=1, max_length=100)
    password: str = Field(min_length=8, max_length=128)

class UserLogin(BaseModel):
    username: str = Field(min_length=1, max_length=100)
    password: str = Field(min_length=8, max_length=128)

class PlayerCreate(BaseModel):
    username: str = Field(min_length=1)

class PlayerEdit(BaseModel):
    username: str = Field(min_length=1)

class Score(BaseModel):
    score: int = Field(gt=0)