import whisper

# Load Whisper Base model (better accuracy than Tiny)
model = whisper.load_model("base")


def transcribe_audio(audio_path):
    result = model.transcribe(audio_path)

    return {
        "transcript": result["text"],
        "language": result["language"]
    }