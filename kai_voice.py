# kai_voice.py — HUMAN + SMART VOICE ENGINE

import asyncio
import edge_tts
import tempfile
import os
import threading
import pygame

pygame.mixer.init()

# 🎙️ Voices
VOICES = {
    "hindi": "hi-IN-SwaraNeural",
    "english": "en-IN-NeerjaNeural"
}


# -------------------------
# SMART LANGUAGE DETECTION
# -------------------------
def detect_language(text):
    hindi_words = ["kya", "hai", "boss", "samay", "kar", "ho"]
    for word in hindi_words:
        if word in text.lower():
            return "hindi"
    return "english"


# -------------------------
# EMOTION STYLE
# -------------------------
def add_emotion(text):
    if "?" in text:
        return text + " 😊"
    if "!" in text:
        return text + " 😄"
    return text


# -------------------------
# AUDIO GENERATION
# -------------------------
async def generate_audio(text, path, voice):
    communicate = edge_tts.Communicate(text, voice, rate="+5%")
    await communicate.save(path)


# -------------------------
# PLAY AUDIO (FAST + NO POPUP)
# -------------------------
def play_audio(path):
    pygame.mixer.music.load(path)
    pygame.mixer.music.play()

    while pygame.mixer.music.get_busy():
        continue


# -------------------------
# MAIN SPEAK FUNCTION
# -------------------------
def _speak_worker(text):
    try:
        lang = detect_language(text)
        voice = VOICES[lang]

        text = add_emotion(text)

        # natural pause
        text = text.replace(",", "...").replace(".", "...")

        with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as f:
            path = f.name

        asyncio.run(generate_audio(text, path, voice))
        play_audio(path)

        os.remove(path)

    except Exception as e:
        print("Voice Error:", e)


def speak(text):
    print("KAI:", text)
    threading.Thread(target=_speak_worker, args=(text,), daemon=True).start()