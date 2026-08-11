import whisper

# Load the lightweight model locally (takes ~70MB memory)
model = whisper.load_model("tiny")


def speech_to_text(audio_path: str) -> str:
    """Convert speech audio to text offline using local Whisper model.

    Args:
        audio_path (str): Path to audio file

    Returns:
        str: Recognized text
    """

    try:
        # Run transcription locally on your machine
        result = model.transcribe(audio_path, fp16=False)

        return result["text"].strip()

    except Exception as e:
        print(f"Whisper Offline Error: {e}")
        return ""