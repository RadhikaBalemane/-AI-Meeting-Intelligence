import whisper

# Load the smallest Whisper model
model = whisper.load_model("tiny")

def transcribe_audio(audio_path):
    result = model.transcribe(audio_path)

    return {
        "transcript": result["text"],
        "language": result["language"]
    }