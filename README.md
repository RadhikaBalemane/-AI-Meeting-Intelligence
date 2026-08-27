# AI Meeting Intelligence Platform

An AI-powered application that converts meeting recordings into structured insights using FastAPI, OpenAI Whisper, Google Gemini, MongoDB Atlas, and Streamlit.

## Features

- Converts meeting audio into text using OpenAI Whisper (Speech-to-Text).
- Generates AI-powered meeting summaries, key decisions, action items, and discussion topics using Google Gemini.
- Converts AI-generated meeting summaries into speech using gTTS (Text-to-Speech).
- Stores meeting transcripts and AI-generated insights in MongoDB Atlas.
- Supports searching previously processed meetings using keywords.
- Provides an interactive Streamlit dashboard for uploading audio and viewing meeting insights.
- REST APIs developed with FastAPI and tested using Swagger UI.

## Tech Stack

- Language: Python
- Backend: FastAPI, Uvicorn
- Frontend: Streamlit
- AI/LLM: OpenAI Whisper, Google Gemini API, gTTS
- Database: MongoDB Atlas, PyMongo
- Validation: Pydantic
- API Testing: Swagger UI

## How It Works

1. Upload a meeting audio file (MP3, WAV, or M4A).
2. OpenAI Whisper transcribes the audio into text.
3. Google Gemini analyzes the transcript and generates meeting insights.
4. gTTS converts the AI-generated summary into an audio response.
5. The transcript and AI-generated insights are stored in MongoDB Atlas.
6. Users can search and view previous meetings through the Streamlit dashboard.

## Learning Outcomes

- Built an end-to-end AI application integrating Speech-to-Text and Generative AI.
- Developed a modular backend using FastAPI and REST APIs.
- Integrated MongoDB Atlas for cloud-based data storage and retrieval.
- Created a Streamlit frontend connected to the FastAPI backend.
- Implemented a searchable meeting history with AI-generated insights.

