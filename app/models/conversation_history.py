from pydantic import BaseModel,Field
from datetime import datetime, timezone
from enum import Enum
from typing import Optional




class Status(Enum):
    ACTIVE = "active"
    CLOSED = "closed"

class Message(BaseModel):
    question : str
    answer : str
    turn_index:int =0
    timestamp: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))


class ConversationHistory(BaseModel ):
    id:str
    project_id:str
    user_id:str
    message : list[Message] = Field(default_factory=list)
    status: Status = Status.ACTIVE
    turn_count:int =0

class ConversationCreate(BaseModel):
    project_id: str
    user_id: str



class PointPyload(BaseModel):
    project_id:str
    conversation_id:str
    message:Message



class PointModel(BaseModel):
    id:str
    vector: list[float]
    payload: PointPyload


