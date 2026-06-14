from pydantic import BaseModel


class TravelPlanRequest(BaseModel):
    destination: str
    days: int = 3
    budget: str
    interests: str
    travel_style: str


class TravelPlanResponse(BaseModel):
    destination: str
    days: int
    travel_plan: str


class ModelInfoResponse(BaseModel):
    available_models: list[str]
    default_model: str