# command_engine.py — CLEAN & STABLE VERSION FOR KAI

import os
import webbrowser
import pyautogui
import subprocess
import psutil
import requests
import datetime
import ctypes

from kai_voice import speak
from emotion_engine import apply_emotion_to_text


# -------------------------------------------------------------------
# HELPER
# -------------------------------------------------------------------
def say(text):
    speak(apply_emotion_to_text(text))


# -------------------------------------------------------------------
# 1) OPEN APPS / WEBSITES
# -------------------------------------------------------------------
def open_application(text):
    apps = {
        "chrome": r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        "notepad": "notepad",
        "calculator": "calc",
        "settings": "ms-settings:",
        "explorer": "explorer",
    }

    websites = {
        "youtube": "https://www.youtube.com",
        "google": "https://www.google.com",
        "instagram": "https://www.instagram.com",
        "facebook": "https://www.facebook.com",
        "whatsapp": "https://web.whatsapp.com",
        "gmail": "https://mail.google.com",
    }

    # Open apps
    for key, path in apps.items():
        if key in text:
            try:
                if "\\" in path:
                    os.startfile(path)
                else:
                    subprocess.Popen(path)
                say(f"{key} open kar rahi hoon Boss.")
            except Exception:
                say(f"{key} open nahi ho pa raha.")
            return True

    # Open websites
    for site, url in websites.items():
        if site in text:
            webbrowser.open(url)
            say(f"{site} open kar diya.")
            return True

    return False


# -------------------------------------------------------------------
# 2) SYSTEM CONTROL
# -------------------------------------------------------------------
def system_control(text):

    if "shutdown" in text:
        say("System shutdown kar rahi hoon Boss.")
        os.system("shutdown /s /t 3")
        return True

    if "restart" in text:
        say("Restart kar rahi hoon.")
        os.system("shutdown /r /t 3")
        return True

    if "sleep" in text:
        say("System sleep mode mein ja raha hai.")
        subprocess.Popen("rundll32.exe powrprof.dll,SetSuspendState 0,1,0")
        return True

    if "lock" in text:
        say("PC lock kar diya.")
        ctypes.windll.user32.LockWorkStation()
        return True

    if "volume up" in text:
        pyautogui.press("volumeup")
        say("Volume badha diya.")
        return True

    if "volume down" in text:
        pyautogui.press("volumedown")
        say("Volume kam kar diya.")
        return True

    if "mute" in text:
        pyautogui.press("volumemute")
        say("Volume mute kar diya.")
        return True

    return False


# -------------------------------------------------------------------
# 3) YOUTUBE CONTROLS
# -------------------------------------------------------------------
def youtube_controls(text):

    if "pause" in text or "play" in text:
        pyautogui.press("k")
        say("Video control kar diya.")
        return True

    if "next" in text:
        pyautogui.hotkey("shift", "n")
        say("Next video.")
        return True

    if "previous" in text:
        pyautogui.hotkey("shift", "p")
        say("Previous video.")
        return True

    if "scroll down" in text:
        pyautogui.scroll(-1500)
        return True

    if "scroll up" in text:
        pyautogui.scroll(1500)
        return True

    if "full screen" in text:
        pyautogui.press("f")
        return True

    if "search" in text:
        pyautogui.press("/")
        say("Search box ready.")
        return True

    return False


# -------------------------------------------------------------------
# 4) BASIC QUERIES
# -------------------------------------------------------------------
def basic_queries(text):

    if "time" in text or "samay" in text:
        now = datetime.datetime.now().strftime("%I:%M %p")
        say(f"Abhi time hai {now}")
        return True

    if "date" in text:
        today = datetime.datetime.now().strftime("%d %B %Y")
        say(f"Aaj ki tareekh hai {today}")
        return True

    if "weather" in text:
        try:
            data = requests.get("https://wttr.in/?format=j1").json()
            temp = data['current_condition'][0]['temp_C']
            desc = data['current_condition'][0]['weatherDesc'][0]['value']
            say(f"Temperature {temp} degree hai aur {desc}")
        except Exception:
            say("Weather data nahi mil pa raha.")
        return True

    return False


# -------------------------------------------------------------------
# 5) DESKTOP AUTOMATION
# -------------------------------------------------------------------
def desktop_automation(text):

    if "type" in text:
        msg = text.replace("type", "").strip()
        pyautogui.write(msg)
        say("Typing complete.")
        return True

    if "enter" in text:
        pyautogui.press("enter")
        return True

    if "close window" in text:
        pyautogui.hotkey("alt", "f4")
        say("Window close kar diya.")
        return True

    if "minimize" in text:
        pyautogui.hotkey("win", "down")
        return True

    if "maximize" in text:
        pyautogui.hotkey("win", "up")
        return True

    return False


# -------------------------------------------------------------------
# 6) SYSTEM STATUS
# -------------------------------------------------------------------
def system_status(text):

    if "cpu" in text:
        cpu = psutil.cpu_percent()
        say(f"CPU usage {cpu} percent.")
        return True

    if "battery" in text:
        battery = psutil.sensors_battery()
        if battery:
            say(f"Battery {battery.percent}% charged.")
        else:
            say("Battery info available nahi hai.")
        return True

    if "ram" in text:
        ram = psutil.virtual_memory().percent
        say(f"RAM usage {ram} percent.")
        return True

    return False


# -------------------------------------------------------------------
# 7) CONNECTIVITY CONTROL
# -------------------------------------------------------------------
def connectivity_controls(text):

    if "wifi off" in text:
        os.system("netsh interface set interface Wi-Fi disable")
        say("WiFi off kar diya.")
        return True

    if "wifi on" in text:
        os.system("netsh interface set interface Wi-Fi enable")
        say("WiFi on kar diya.")
        return True

    if "bluetooth" in text:
        os.system("start ms-settings:bluetooth")
        say("Bluetooth settings open kar diya.")
        return True

    return False


# -------------------------------------------------------------------
# MAIN COMMAND ROUTER
# -------------------------------------------------------------------
def process_user_command(text):

    text = text.lower()

    if (
        open_application(text)
        or system_control(text)
        or youtube_controls(text)
        or basic_queries(text)
        or desktop_automation(text)
        or system_status(text)
        or connectivity_controls(text)
    ):
        return

    say("Sorry Boss, ye command mujhe samajh nahi aayi.")