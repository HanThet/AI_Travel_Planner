import requests
from app.preprocessing import preprocess_destination, preprocess_interests


class AITravelPlanner:

    def __init__(self):
        self.api_url = "http://localhost:11434/api/generate"
        self.model_name = "llama3.2:1b"

    def generate_plan(
        self,
        destination: str,
        days: int,
        budget: str,
        interests: str,
        travel_style: str
    ) -> str:

        destination = preprocess_destination(destination)
        interests = preprocess_interests(interests)

        prompt = f"""
Create a {days}-day itinerary for {destination}.

Budget: {budget}
Interests: {interests}
Travel Style: {travel_style}

Generate ALL days from Day 1 to Day {days}.

Return ONLY markdown tables.

Example format:

## Day X

| Category | Details |
|----------|---------|
| Morning | ... |
| Afternoon | ... |
| Evening | ... |
| Food Recommendation | ... |
| Transportation Tip | ... |

Requirements:
- Real places only
- Different attractions every day
- No repeated activities
- Tourist friendly
- Match budget and travel style
- Complete every day

Start immediately with Day 1.
"""

        response = requests.post(
            self.api_url,
            json={
                "model": self.model_name,
                "prompt": prompt,
                "stream": False,
                "options": {
                    "temperature": 0.7,
                    "num_predict": 5000
                }
            }
        )

        result = response.json()
        return result["response"]