from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime, timezone


class Objective(BaseModel):
    title: str
    description: Optional[str] = None

class Feature(BaseModel):
    name: str
    description: Optional[str] = None

class Risk(BaseModel):
    description: Optional[str] = None

class ProjectDescription(BaseModel):
    id: Optional[str] = None
    title: str = Field(..., description="Project Title")
    refined_description: str = Field(..., description="Project Description")
    main_objectives: List[Objective] = Field(default_factory=list)
    key_features: List[Feature] = Field(default_factory=list)
    risks: List[Risk] = Field(default_factory=list)
    # created_at: datetime = Field(default_factory=datetime.utcnow)
    # last_updated: datetime = Field(default_factory=datetime.utcnow)
    created_at: str = "2025-10-21T12:00:00"
    last_updated: str = "2025-10-21T12:00:00"
    user_id: Optional[str] = None  # TODO : add users if needed

class SaveProjectRequest(BaseModel):
    llm_response: str