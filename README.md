# AI Travel Planner

## Project Overview

AI Travel Planner is a website that can generatea a personalized travel plan using AI. Users can enter a destination, duration, their budget, interests, and their travel style, and the system will make a detailed travel plan.

This project was made using Streamlit as the frontend, FastAPI as backend, and Ollama with the Llama 3.2 model for AI generation.

---

## Features

* Generate personalized travel plan
* Different budget types (Low, Medium, High)
* Different travel styles
* Day-by-day plan generation
* Food recommendations
* Transportation tips
* Real tourist attractions and locations
* User-friendly web

---


### Frontend

* Streamlit

### Backend

* FastAPI
* Uvicorn

### AI Model

* Llama 3.2 1B

### Programming Language

* Python 3.12

---

## Project Structure

AI_Travel_Planner/
│
├── app/
│   ├── main.py
│   ├── travel_planner.py
│   ├── preprocessing.py
│   └── schemas.py
│
├── streamlit_app.py
├── requirements.txt
└── README.md

### 1. Create and Activate Virtual Environment

python -m venv TP_env

TP_env\Scripts\activate

### 4. Install Requirements

fastapi
uvicorn
streamlit
requests
transformers
torch
pydantic
sentencepiece
### 5. Install and Download Ollama

ollama pull llama3.2:1b

## Running the Application

### Start FastAPI Backend

uvicorn app.main:app --reload

Backend URL:

http://127.0.0.1:8000

### Start Streamlit Frontend

Open a second terminal:

streamlit run streamlit_app.py

Frontend URL:

http://localhost:8501

## How It Works

1. User enters travel information.
2. Streamlit sends the data to FastAPI.
3. FastAPI processes the request.
4. Ollama generates a travel plan using Llama 3.2.
5. The generated plan is returned to Streamlit.
6. The plan is displayed to the user.

---

## Sample Input

Destination: Tokyo

Days: 5

Budget: Medium

Interests: Food, Temples

Travel Style: Relaxed

---

## Expected Output

A detailed 5-day plan containing:

* Morning activities
* Afternoon activities
* Evening activities
* Food recommendations
* Transportation tips

---
