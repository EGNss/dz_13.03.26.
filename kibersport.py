from pydantic import BaseModel, Field, validator
from enum import Enum
from typing import Optional

class PlayerRole(str, Enum):
    AWPER = "AWPER"
    RIFLER = "RIFLER"
    CAPTAIN = "CAPTAIN"
    SUPPORT = "SUPPORT"
    COACH = "COACH"

class PlayerBase(BaseModel):
    nickname: str = Field(min_length=2, max_length=30)
    real_name: str = Field(min_length=3, max_length=50)
    game: str = "CS2"
    team: str = Field(min_length=2, max_length=50)
    country: str = Field(min_length=2, max_length=30)
    age: int = Field(ge=16, le=40)
    prize_money: int = Field(ge=0)
    role: PlayerRole

    @validator('nickname')
    def check_nickname(cls, v):
        if not v[0].isalpha():
            raise ValueError('Ник должен начинаться с буквы!')
        if not v.isalnum():
            raise ValueError('В нике можно только латинские буквы и цифры')
        return v

    @validator('real_name')
    def check_real_name(cls, v):
        if not v.replace(" ", "").isalpha():
            raise ValueError('В имени не должно быть цифр или знаков')
        return v

    @validator('country')
    def format_country(cls, v):
        return v.title()

class PlayerCreate(PlayerBase):
    pass

class Player(PlayerCreate):
    player_id: int