from pydantic import BaseModel

class Tweet(BaseModel):
    user_id: int
    content: str
