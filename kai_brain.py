# kai_brain.py — FINAL OFFLINE + MEMORY AI BRAIN

import datetime
import webbrowser
import random

from memory_manager import remember, recall


# ------------------------------------
# RESPONSES (PERSONALITY)
# ------------------------------------
RESPONSES = {
    "greeting": [
        "Namaste Boss, kaise ho?",
        "Haan Boss, main yahin hoon!",
        "Ji Boss, boliye…"
    ],
    "who_are_you": [
        "Main KAI hoon, aapki personal AI assistant.",
        "KAI present Boss!"
    ],
    "joke": [
        "Boss ek joke suno… Computer ka favourite snack kya hota hai? Micro-chips!",
        "Python ne Java se break up kyu kiya? Kyunki usko space chahiye thi!"
    ],
    "compliment": [
        "Boss aap kaafi smart ho 😎",
        "Aapka style next level hai Boss!"
    ],
    "sad": [
        "Boss tension mat lo… main hoon na ❤️",
        "Sab theek ho jayega Boss."
    ]
}


# ------------------------------------
# INTENTS
# ------------------------------------
INTENTS = {
    "greeting": ["hello", "hi", "namaste", "hey"],
    "who_are_you": ["who are you", "tum kaun ho"],
    "joke": ["joke", "hasao"],
    "compliment": ["smart", "handsome", "cute"],
    "sad": ["sad", "mood off"],

    "youtube": ["youtube", "open youtube", "yt"],
    "time": ["time", "samay"],
    "date": ["date", "taarikh"],

    "stop": ["stop", "bye", "sleep"]
}


# ------------------------------------
# INTENT DETECTION
# ------------------------------------
def detect_intent(text):
    text = text.lower()

    for intent, keywords in INTENTS.items():
        for kw in keywords:
            if kw in text:
                return intent

    return None


# ------------------------------------
# MAIN BRAIN FUNCTION
# ------------------------------------
def process_offline_command(text):
    text = text.lower()

    # --------------------------------
    # 🧠 MEMORY SYSTEM
    # --------------------------------
    if "my name is" in text or "mera naam" in text:
        name = text.replace("my name is", "").replace("mera naam", "").strip()
        remember("name", name)
        return {
            "reply": f"Okay Boss, ab mujhe yaad rahega… aapka naam {name} hai.",
            "action": None
        }

    if "what is my name" in text or "mera naam kya hai" in text:
        name = recall("name")
        if name:
            return {
                "reply": f"Boss, aapka naam {name} hai.",
                "action": None
            }
        else:
            return {
                "reply": "Boss, aapne abhi tak apna naam nahi bataya.",
                "action": None
            }

    # --------------------------------
    # INTENT DETECTION
    # --------------------------------
    intent = detect_intent(text)

    if not intent:
        return {
            "reply": "Thoda clearly bolo Boss… main samajhne ki koshish kar rahi hoon.",
            "action": None
        }

    # --------------------------------
    # ACTIONS
    # --------------------------------
    if intent == "youtube":
        webbrowser.open("https://youtube.com")
        return {
            "reply": "YouTube khol rahi hoon Boss.",
            "action": "youtube"
        }

    if intent == "time":
        now = datetime.datetime.now().strftime("%I:%M %p")
        return {
            "reply": f"Abhi time {now} ho raha hai.",
            "action": None
        }

    if intent == "date":
        today = datetime.datetime.now().strftime("%d %B %Y")
        return {
            "reply": f"Aaj ki taarikh hai {today}.",
            "action": None
        }

    if intent == "stop":
        return {
            "reply": "Theek hai Boss, main chup ho jaungi.",
            "action": "sleep"
        }

    # --------------------------------
    # NORMAL RESPONSES
    # --------------------------------
    if intent in RESPONSES:
        return {
            "reply": random.choice(RESPONSES[intent]),
            "action": None
        }

    return {
        "reply": "Main samajh nahi paayi Boss.",
        "action": None
    }