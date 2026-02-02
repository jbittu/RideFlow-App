from pydantic import BaseModel
from datetime import datetime

class BlacklistToken(BaseModel):
    token: str
    createdAt: datetime = Field(default_factory=datetime.utcnow)
