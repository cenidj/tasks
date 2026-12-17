from pydantic import BaseModel, ConfigDict, Field


class TaskCreate(BaseModel):
    description: str = Field(min_length=3, max_length=150)
    isDone: bool = Field(examples=[True, False])


class TaskResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    description: str
    isDone: bool
