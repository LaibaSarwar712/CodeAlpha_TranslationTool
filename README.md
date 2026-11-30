# CodeAlpha Artificial Intelligence Internship Projects

This repository contains three projects completed for the CodeAlpha Artificial Intelligence Internship. Each project has its own folder and setup instructions.

## Project 1 — Language Translation Tool
**Folder:** Root directory  
A Streamlit application for translating text between languages, detecting the source language, and listening to translated text with text-to-speech.

**Tech:** Python, Streamlit, deep-translator, gTTS  
**Run:** Install the root requirements and launch with `streamlit run app.py`.

## Project 3 — AI Music Generation
**Folder:** CodeAlpha_AIMusicGeneration  
A text-to-music application using Meta MusicGen-small through the Hugging Face Inference API. Users can describe a genre, mood and instruments, preview generated audio, and download it.

**Tech:** Python, Streamlit, Hugging Face Inference API  
**Run:** Follow the folder README. A Hugging Face token with Inference Providers access is required.

## Project 4 — Object Detection and Tracking
**Folder:** CodeAlpha_ObjectDetectionAndTracking  
A computer-vision application using YOLOv8 for object detection in images and ByteTrack for tracking objects across video frames.

**Tech:** Python, Streamlit, Ultralytics YOLOv8, OpenCV, ByteTrack  
**Run:** Install the folder requirements and launch with `streamlit run app.py`. The YOLOv8 nano weights are downloaded on first use.

## Project 2 — FAQ Chatbot
The FAQ chatbot is maintained in its own repository:
[CodeAlpha_FAQChatbot](https://github.com/LaibaSarwar712/CodeAlpha_FAQChatbot)

## Automated checks
GitHub Actions checks Python syntax, installs project dependencies, runs YOLOv8/ByteTrack smoke tests, and runs unit tests for the FAQ chatbot and AI music generation.

## Internship author
Laiba Sarwar
