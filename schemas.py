from pydantic import BaseModel, Field

class AskRequest(BaseModel):
    message: str = Field(min_length=1, description="User's question or message")

class AskResponse(BaseModel):
    response: str
    matched_question: str
    confidence: float

class RecentItem(BaseModel):
    id: int
    user_text: str
    bot_text: str
    matched_question: str
    confidence: float
    timestamp: str
