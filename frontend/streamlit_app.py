import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="AI Travel Planner",
    page_icon="✈️"
)

st.title("✈️ AI Travel Planner")
st.write("Generate a personalized travel itinerary using AI.")

destination = st.text_input(
    "Destination",
    placeholder="Enter the name of the city or country you want to visit..."
)

days = st.number_input(
    "Number of Days",
    min_value=1,
    max_value=14,
    value=3
)

budget = st.selectbox(
    "Budget",
    ["Low", "Medium", "High"]
)

interests = st.text_area(
    "Interests",
    placeholder="Food, shopping, temples, beaches..."
)

travel_style = st.selectbox(
    "Travel Style",
    [
        "Relaxed",
        "Adventure",
        "Luxury",
        "Backpacking",
        "Family-Friendly"
    ]
)

if st.button("Generate Travel Plan"):

    if not destination.strip():
        st.warning("Please enter a destination.")

    else:

        payload = {
            "destination": destination,
            "days": days,
            "budget": budget,
            "interests": interests,
            "travel_style": travel_style
        }

        try:

            response = requests.post(
                f"{API_URL}/generate-plan",
                json=payload
            )

            if response.status_code == 200:

                result = response.json()

                st.success("Travel plan generated successfully!")

                st.subheader(
                    f"Travel Plan for {result['destination']}"
                )

                st.write(result["travel_plan"])

            else:

                st.error(
                    f"API Error: {response.status_code}"
                )

                st.write(response.json())

        except requests.exceptions.ConnectionError:

            st.error(
                "Could not connect to FastAPI backend."
            )

        except Exception as e:

            st.error(
                f"An unexpected error occurred: {str(e)}"
            )