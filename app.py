import gradio as gr

from modules.stt import speech_to_text
from modules.intent import predict_intent
from modules.response import generate_response
from modules.tts import text_to_speech


def voice_assistant(audio_path):

    if audio_path is None:
        return (
            "No audio received.",
            "",
            "",
            None
        )

    # Speech → Text
    text = speech_to_text(audio_path)

    if text == "":
        return (
            "Couldn't recognize speech.",
            "",
            "",
            None
        )

    # Intent Detection
    intent, confidence = predict_intent(text)

    # Response Generation
    reply = generate_response(
        text,
        intent
    )

    # Text → Speech
    audio = text_to_speech(reply)

    return (
        text,
        f"{intent} ({confidence:.2f})",
        reply,
        audio
    )


demo = gr.Interface(
    fn=voice_assistant,

    inputs=gr.Audio(
        sources=["microphone"],
        type="filepath",
        label="🎤 Speak"
    ),

    outputs=[
        gr.Textbox(label="Recognized Text"),
        gr.Textbox(label="Predicted Intent"),
        gr.Textbox(label="Assistant Response"),
        gr.Audio(label="Voice Response")
    ],

    title="🎙️ AI Voice Assistant",

    description="""
Whisper → DistilBERT → Gemini → gTTS
""",

    theme=gr.themes.Soft()
)

if __name__ == "__main__":
    demo.launch()