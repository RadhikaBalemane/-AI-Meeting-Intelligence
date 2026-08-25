import whisper

# Load Whisper Base model once when the server starts.
model = whisper.load_model("base")


def transcribe_audio(audio_path: str):
    """
    Transcribe an audio file using Whisper Base model.
    """

    result = model.transcribe(audio_path)

    return {
        "transcript": result["text"],
        "language": result["language"]
    }