import asyncio
import edge_tts
import tempfile
import os
import playsound

async def speak(text):
    # Create temp audio file
    with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as f:
        temp_path = f.name

    # Generate speech
    communicate = edge_tts.Communicate(text, "en-US-AriaNeural")
    await communicate.save(temp_path)

    # Play audio
    playsound.playsound(temp_path)

    # Cleanup
    os.remove(temp_path)

asyncio.run(speak("KAI voice system is now online Boss"))