from gtts import gTTS
import os

# Folder to save generated audio
TTS_DIRECTORY = "tts_audio"
os.makedirs(TTS_DIRECTORY, exist_ok=True)


def generate_summary_audio(summary: str, filename: str):

    output_path = os.path.join(
        TTS_DIRECTORY,
        f"{filename}.mp3"
    )

    tts = gTTS(
        text=summary,
        lang="en",
        slow=False
    )

    tts.save(output_path)

    return output_path