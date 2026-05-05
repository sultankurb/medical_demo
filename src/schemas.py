from pydantic import BaseModel


class Users(BaseModel):
    card_numbers: str
    email: str
