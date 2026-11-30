# CodeAlpha Task 3 — AI Music Generation

A Streamlit application that turns a text prompt into an audio track using Meta's MusicGen-small model through the Hugging Face Inference API.

## Features
- Text-to-music generation from a natural-language description
- Audio preview in the browser
- MP3 download
- Clear setup and API error messages

## Requirements
- Python 3.10+
- A Hugging Face access token permitted to use Inference Providers
- Internet connection

## Run locally
1. Open this folder in a terminal.
2. Create and activate a Python virtual environment.
3. Install dependencies with: pip install -r requirements.txt

Set the HF_TOKEN environment variable before launching.

Windows PowerShell:
$env:HF_TOKEN="your_hugging_face_token"
streamlit run app.py

macOS/Linux:
export HF_TOKEN="your_hugging_face_token"
streamlit run app.py

Never commit your token to GitHub. Model access, provider availability and generation time depend on Hugging Face.

## Tests
Run: python -m unittest test_music_generator.py -v

The automated tests mock the remote API; they verify request handling without consuming model credits.
