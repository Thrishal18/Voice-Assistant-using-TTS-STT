# 🎙️ AI Voice Assistant

A local-first voice assistant that listens to your speech, figures out what
you want, generates a natural-language reply, and speaks it back to you —
all through a simple Gradio web UI.

**Pipeline:** `Whisper (STT)` → `DistilBERT (Intent Classification)` → `Gemini (Response Generation)` → `gTTS (Text-to-Speech)`

## How it works

1. **Speech-to-Text** — Your microphone recording is transcribed locally
   using OpenAI's [Whisper](https://github.com/openai/whisper) (`tiny`
   model, runs offline).
2. **Intent Detection** — The transcribed text is classified into one of
   ~38 intents (e.g. `weather`, `alarm`, `reminder`, `music`, `navigation`,
   `programming`, `small_talk`, ...) using a fine-tuned DistilBERT model
   loaded from `models/intent_model`.
3. **Response Generation** — The recognized text and predicted intent are
   sent to Google's Gemini (`gemini-2.5-flash`) to produce a short, natural
   reply.
4. **Text-to-Speech** — The reply is converted to speech with
   [gTTS](https://pypi.org/project/gTTS/) and played back in the browser.

## Project structure

```
.
├── app.py                  # Gradio Interface UI (single audio input)
├── app2.py                 # Gradio Blocks UI (button-triggered flow)
├── main.py                 # Minimal entry-point stub
├── models/
│   └── intent_model/       # Fine-tuned DistilBERT intent classifier
├── modules/
│   ├── stt.py               # Speech-to-text (Whisper)
│   ├── intent.py            # Intent classification (DistilBERT)
│   ├── response.py          # Response generation (Gemini)
│   └── tts.py                # Text-to-speech (gTTS)
└── outputs/                 # Generated speech responses (response.mp3)
```

## Fine-Tuned Model

The fine-tuned model weights for this project can be found on Hugging Face:
🔗 **[thrishalvv/faq-intent-classifier](https://huggingface.co/thrishalvv/faq-intent-classifier)**

## Requirements

- Python 3.11
- A [Gemini API key](https://aistudio.google.com/app/apikey)
- `ffmpeg` installed and available on your `PATH` (required by Whisper)

## Setup

1. **Clone the repo and install dependencies**

   Using [uv](https://github.com/astral-sh/uv) (recommended — this project
   ships a `uv.lock`):

   ```bash
   uv sync
   ```

   Or with `pip`:

   ```bash
   pip install -r requirements.txt
   ```

2. **Configure environment variables**

   Create a `.env` file in the project root:

   ```env
   GEMINI_API_KEY=your_gemini_api_key_here
   ```

3. **Run the app**

   ```bash
   python app.py
   ```

   (or `python app2.py` for the alternate Blocks-based UI)

   Gradio will print a local URL (usually `http://127.0.0.1:7860`) — open
   it in your browser, grant microphone access, and start talking.

## Usage

1. Click the microphone and record a message.
2. The app transcribes your speech, detects the intent, and shows both
   alongside the generated reply.
3. Press play on the returned audio to hear the assistant's spoken
   response.

## Notes

- The first run will download the Whisper `tiny` model and any missing
  Hugging Face model files, so it may take a moment.
- `outputs/response.mp3` is overwritten on every request.
- `.env` holds secrets and is git-ignored — never commit real API keys.
