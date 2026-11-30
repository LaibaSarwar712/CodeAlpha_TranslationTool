import os
import requests

MODEL_URL = "https://router.huggingface.co/hf-inference/models/facebook/musicgen-small"

def generate_music(prompt: str, token: str | None = None, timeout: int = 180) -> bytes:
    prompt = prompt.strip()
    if not prompt:
        raise ValueError("Please enter a music description.")
    token = token or os.getenv("HF_TOKEN")
    if not token:
        raise RuntimeError("HF_TOKEN is missing. Add your Hugging Face access token to the environment.")
    response = requests.post(
        MODEL_URL,
        headers={"Authorization": f"Bearer {token}", "Accept": "audio/mpeg"},
        json={"inputs": prompt, "options": {"wait_for_model": True}},
        timeout=timeout,
    )
    if response.status_code != 200:
        try:
            detail = response.json().get("error", response.text)
        except ValueError:
            detail = response.text
        raise RuntimeError(f"Music generation failed ({response.status_code}): {detail}")
    if not response.content:
        raise RuntimeError("The model returned an empty audio file.")
    if "json" in response.headers.get("content-type", ""):
        raise RuntimeError("The model returned an error instead of audio. Check the token and model availability.")
    return response.content
