import streamlit as st
from music_generator import generate_music

st.set_page_config(page_title="AI Music Generator", page_icon="🎵", layout="centered")
st.title("🎵 AI Music Generator")
st.write("Create a short music track from a text description using Meta's MusicGen model.")

prompt = st.text_area(
    "Describe the music you want",
    placeholder="Example: Calm cinematic piano with soft strings, peaceful and inspirational",
    height=110,
)
st.caption("Be specific about genre, instruments, mood and tempo for better results.")

if st.button("Generate Music", type="primary", use_container_width=True):
    if not prompt.strip():
        st.warning("Please describe the music first.")
    else:
        with st.spinner("Generating your music. This may take a minute..."):
            try:
                audio = generate_music(prompt)
                st.success("Your music is ready!")
                st.audio(audio, format="audio/mpeg")
                st.download_button(
                    "Download MP3",
                    data=audio,
                    file_name="codealpha_ai_music.mp3",
                    mime="audio/mpeg",
                    use_container_width=True,
                )
            except Exception as error:
                st.error(str(error))

with st.expander("Setup instructions"):
    st.markdown(
        "1. Create a Hugging Face access token with permission to call Inference Providers.\n"
        "2. Set it as the HF_TOKEN environment variable.\n"
        "3. Install dependencies with pip install -r requirements.txt.\n"
        "4. Run streamlit run app.py."
    )
