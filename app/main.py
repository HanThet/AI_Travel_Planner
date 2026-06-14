from fastapi import FastAPI, HTTPException
from app.travel_planner import AITravelPlanner
from app.schemas import TravelPlanRequest, TravelPlanResponse, ModelInfoResponse

app = FastAPI(
    title="AI Travel Planner API",
    description="A simple API for generating AI-based travel itineraries.",
    version="1.0.0"
)

AVAILABLE_MODELS = ["llama3.2:1b"]

DEFAULT_MODEL = "llama3.2:1b"

travel_planner = AITravelPlanner()


@app.get("/")
def read_root():
    return {"message": "Welcome to the AI Travel Planner API"}


@app.get("/models", response_model=ModelInfoResponse)
def get_models():
    return ModelInfoResponse(
        available_models=AVAILABLE_MODELS,
        default_model=DEFAULT_MODEL
    )


@app.post("/generate-plan", response_model=TravelPlanResponse)
def generate_travel_plan(request: TravelPlanRequest):
    try:
        if not request.destination.strip():
            raise HTTPException(status_code=400, detail="Destination cannot be empty.")

        if request.days < 1:
            raise HTTPException(status_code=400, detail="Days must be at least 1.")

        travel_plan = travel_planner.generate_plan(
            destination=request.destination,
            days=request.days,
            budget=request.budget,
            interests=request.interests,
            travel_style=request.travel_style
        )

        return TravelPlanResponse(
            destination=request.destination,
            days=request.days,
            travel_plan=travel_plan
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))