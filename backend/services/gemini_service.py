import os
import json
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-3.6-flash")


def generate_meeting_insights(transcript: str):

    prompt = f"""
You are an AI Meeting Assistant.

Analyze the following meeting transcript and return ONLY valid JSON.

Transcript:
{transcript}

Return in this exact JSON format:

{{
    "summary": "2-3 sentence meeting summary",

    "key_decisions": [
        "Decision 1",
        "Decision 2"
    ],

    "action_items": [
        {{
            "task": "Task description",
            "owner": "Person name"
        }}
    ],

    "discussion_topics": [
        "Topic 1",
        "Topic 2"
    ]
}}
"""

    response = model.generate_content(prompt)

    cleaned_response = response.text.replace("```json", "").replace("```", "").strip()

    return json.loads(cleaned_response)