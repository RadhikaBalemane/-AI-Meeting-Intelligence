from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
import shutil
import os

# AI Services
from services.whisper_service import transcribe_audio
from services.gemini_service import generate_meeting_insights
from services.tts_service import generate_summary_audio

# Database Services
from services.database_service import (
    save_meeting,
    get_all_meetings,
    get_meeting_by_id,
    search_meetings
)

# Authentication
from models.user_model import UserSignup, UserLogin
from auth.auth_service import signup_user, login_user


# =====================================================
# FastAPI App
# =====================================================

app = FastAPI(
    title="AI Meeting Intelligence Platform",
    version="1.0.0",
    description="Production AI Meeting Intelligence Platform Backend"
)

# Allow Streamlit frontend to connect
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Upload folder
UPLOAD_DIRECTORY = "uploads"
os.makedirs(UPLOAD_DIRECTORY, exist_ok=True)


# =====================================================
# Home API
# =====================================================

@app.get("/")
async def home():
    return {
        "message": "Welcome to AI Meeting Intelligence Platform",
        "version": "1.0.0",
        "status": "Backend is running successfully!"
    }


# =====================================================
# Upload Audio API
# =====================================================

@app.post("/upload-audio")
async def upload_audio(audio: UploadFile = File(...)):

    file_path = os.path.join(
        UPLOAD_DIRECTORY,
        audio.filename
    )

    # Save uploaded file
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(audio.file, buffer)

    # ---------------- Whisper STT ---------------- #

    transcript_result = transcribe_audio(file_path)

    # ---------------- Gemini ---------------- #

    meeting_insights = generate_meeting_insights(
        transcript_result["transcript"]
    )

    # ---------------- MongoDB Document ---------------- #

    meeting_document = {
        "meeting_title": audio.filename,
        "speaker": "Radhika",
        "language": transcript_result["language"],
        "transcript": transcript_result["transcript"],
        "summary": meeting_insights["summary"],
        "key_decisions": meeting_insights["key_decisions"],
        "action_items": meeting_insights["action_items"],
        "discussion_topics": meeting_insights["discussion_topics"]
    }

    # Save in MongoDB
    meeting_id = save_meeting(meeting_document)

    # ---------------- TTS ---------------- #

    summary_audio = generate_summary_audio(
        meeting_insights["summary"],
        audio.filename.split(".")[0]
    )

    return {
        "message": "Meeting processed and saved successfully.",
        "meeting_id": meeting_id,
        "summary_audio": summary_audio,
        **meeting_document
    }


# =====================================================
# Get All Meetings
# =====================================================

@app.get("/meetings")
async def get_meetings():

    meetings = get_all_meetings()

    return {
        "total_meetings": len(meetings),
        "meetings": meetings
    }


# =====================================================
# Get Single Meeting
# =====================================================

@app.get("/meeting/{meeting_id}")
async def get_single_meeting(meeting_id: str):

    meeting = get_meeting_by_id(meeting_id)

    if meeting:
        return meeting

    return {
        "message": "Meeting not found."
    }


# =====================================================
# Search Meetings
# =====================================================

@app.get("/search-meetings")
async def search_meeting(keyword: str):

    meetings = search_meetings(keyword)

    return {
        "results_found": len(meetings),
        "meetings": meetings
    }


# =====================================================
# Authentication APIs
# =====================================================

@app.post("/signup")
async def signup(user: UserSignup):
    return signup_user(user)


@app.post("/login")
async def login(user: UserLogin):
    return login_user(user)