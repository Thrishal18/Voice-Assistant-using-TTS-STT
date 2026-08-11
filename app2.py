import gradio as gr

from modules.stt import speech_to_text
from modules.intent import predict_intent
from modules.response import generate_response
from modules.tts import text_to_speech


def assistant(audio):

    text = speech_to_text(audio)

    intent, score = predict_intent(text)

    reply = generate_response(
        text,
        intent
    )

    audio_file = text_to_speech(reply)

    return (
        text,
        intent,
        score,
        reply,
        audio_file
    )


with gr.Blocks(theme=gr.themes.Soft()) as demo:

    gr.Markdown(
        "# 🎙️ AI Voice Assistant"
    )

    gr.Markdown(
        "Whisper STT → DistilBERT → Gemini → gTTS"
    )

    mic = gr.Audio(
        sources=["microphone"],
        type="filepath",
        label="Record Voice"
    )

    btn = gr.Button(
        "Generate Response"
    )

    speech = gr.Textbox(
        label="Speech-to-Text"
    )

    intent = gr.Textbox(
        label="Detected Intent"
    )

    confidence = gr.Number(
        label="Confidence"
    )

    response = gr.Textbox(
        label="Gemini Response",
        lines=5
    )

    voice = gr.Audio(
        label="Assistant Voice"
    )

    btn.click(
        assistant,
        inputs=mic,
        outputs=[
            speech,
            intent,
            confidence,
            response,
            voice
        ]
    )

demo.launch()