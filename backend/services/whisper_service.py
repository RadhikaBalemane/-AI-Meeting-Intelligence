import whisper

# Don't load Whisper during app startup.
model = None


def get_model():
    global model
    if model is None:
        model = whisper.load_model("tiny")
    return model


def transcribe_audio(audio_path):
    whisper_model = get_model()

    result = whisper_model.transcribe(audio_path)

    return {
        "transcript": result["text"],
        "language": result["language"]
    }