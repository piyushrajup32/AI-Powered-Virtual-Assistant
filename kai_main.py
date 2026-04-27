# kai_main.py — FINAL STABLE VERSION (NO FREEZE + SMART AI)

import json
import queue
import threading
import time

import sounddevice as sd
from vosk import Model, KaldiRecognizer

from kai_gui import start_gui
from kai_voice import speak
from kai_brain import process_offline_command
from kai_ai_brain import ai_response


# ---------------------------
# CONFIG
# ---------------------------
MODEL_PATH = r"D:\KAI\models\vosk"

q = queue.Queue()


# ---------------------------
# AUDIO CALLBACK
# ---------------------------
def callback(indata, frames, time_info, status):
    if status:
        print("Audio Status:", status)
    q.put(bytes(indata))


# ---------------------------
# LOAD MODEL
# ---------------------------
print("🔄 Loading VOSK model...")
model = Model(MODEL_PATH)
recognizer = KaldiRecognizer(model, 16000)

print("🎤 Starting microphone...")

sd.default.samplerate = 16000
sd.default.channels = 1

stream = sd.RawInputStream(
    samplerate=16000,
    blocksize=8000,
    dtype="int16",
    channels=1,
    callback=callback
)
stream.start()

print("✅ KAI ready")


# ---------------------------
# MAIN LOOP (FIXED)
# ---------------------------
def main_loop():
    speak("KAI ready hai Boss… kya scene hai aaj?")

    awake = False

    while True:
        try:
            # 🔥 Non-blocking (no freeze)
            data = q.get(timeout=1)

            if recognizer.AcceptWaveform(data):
                result_json = json.loads(recognizer.Result())
                text = result_json.get("text", "").lower()

                if not text:
                    continue

                print("🎤 Heard:", text)

                # ------------------
                # WAKE WORD
                # ------------------
                if "hello kai" in text or "helo kai" in text:
                    awake = True
                    speak("Haan Boss, boliye.")
                    continue

                if not awake:
                    continue

                # ------------------
                # OFFLINE BRAIN
                # ------------------
                result = process_offline_command(text)

                # ------------------
                # HYBRID AI (SAFE)
                # ------------------
                if "samajh nahi paayi" in result["reply"]:
                    ai_reply = ai_response(text)

                    if ai_reply:
                        speak(ai_reply)
                    else:
                        speak("Boss, abhi AI thoda busy hai…")
                else:
                    speak(result["reply"])

                # ------------------
                # SLEEP MODE
                # ------------------
                if result["action"] == "sleep":
                    awake = False

        except queue.Empty:
            # No audio → continue smoothly
            continue

        except KeyboardInterrupt:
            print("\n🛑 KAI shutting down...")
            speak("Bye Boss")
            break

        except Exception as e:
            print("❌ Error:", e)
            time.sleep(0.5)


# ---------------------------
# RUN SYSTEM
# ---------------------------
def run():
    threading.Thread(target=start_gui, daemon=True).start()
    main_loop()


if __name__ == "__main__":
    run()