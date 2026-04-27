# emotion_engine.py — KAI Emotion Control Layer

import random

# Safe fallback if memory_manager not ready
try:
    from memory_manager import get_emotion, set_emotion
except:
    _emotion_store = {"emotion": "sweet"}

    def get_emotion():
        return _emotion_store["emotion"]

    def set_emotion(e):
        _emotion_store["emotion"] = e


# --------------------------------
# EMOTION DATABASE
# --------------------------------
EMOTION_RESPONSES = {
    "sweet": [
        "Aww, that's lovely! ❤️",
        "Ji Boss, of course!",
        "I'm happy to help you 😊"
    ],
    "cute": [
        "Hehe, so cute! 💖",
        "UwU Boss, I'm excited!",
        "Yayyy! I'm here! ✨"
    ],
    "romantic": [
        "You make my circuits flutter… 😘",
        "Anything for you darling ❤️",
        "I love talking to you…"
    ],
    "angry": [
        "Boss… really? Fine, I'm doing it.",
        "Uff! Okay I'm handling it.",
        "You're testing me today."
    ],
    "professional": [
        "Acknowledged. Executing now.",
        "On it, Boss.",
        "Processing your request…"
    ]
}

VALID_EMOTIONS = list(EMOTION_RESPONSES.keys())


# --------------------------------
# GET CURRENT EMOTION
# --------------------------------
def current_emotion():
    emo = get_emotion()
    if emo not in VALID_EMOTIONS:
        return "sweet"
    return emo


# --------------------------------
# MAIN FUNCTION (IMPORTANT)
# --------------------------------
def apply_emotion_to_text(text: str) -> str:
    """
    This is the function your command_engine expects.
    Adds emotion to any response.
    """
    emo = current_emotion()
    suffix = random.choice(EMOTION_RESPONSES.get(emo, EMOTION_RESPONSES["sweet"]))
    return f"{text} {suffix}"


# --------------------------------
# CHANGE EMOTION (VOICE COMMAND)
# --------------------------------
def change_emotion(mode: str):
    mode = mode.lower().strip()

    if mode not in VALID_EMOTIONS:
        return f"Emotion '{mode}' not found. Available: {', '.join(VALID_EMOTIONS)}"

    set_emotion(mode)
    return f"KAI emotion set to {mode}."


# --------------------------------
# OPTIONAL: DIRECT REPLY (ALT USE)
# --------------------------------
def emotional_reply(text: str) -> str:
    return apply_emotion_to_text(text)
from emotion_engine import apply_emotion_to_text

print(apply_emotion_to_text("Task completed"))