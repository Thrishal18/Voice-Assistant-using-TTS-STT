import os

from gtts import gTTS

OUTPUT_DIR = "outputs"

os.makedirs(
    OUTPUT_DIR,
    exist_ok=True
)


def text_to_speech(
    text: str,
    language="en"
):
    """
    Convert text to speech.

    Returns path of generated mp3.
    """

    output_path = os.path.join(
        OUTPUT_DIR,
        "response.mp3"
    )

    try:

        tts = gTTS(
            text=text,
            lang=language,
            slow=False
        )

        tts.save(output_path)

        return output_path

    except Exception as e:

        print(f"TTS Error: {e}")

        return None