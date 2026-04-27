# kai_gui.py – FINAL FIXED VERSION (runs in main thread)

import tkinter as tk
from PIL import Image, ImageTk, ImageSequence
import threading
import time
import os

CURRENT_STATE = "idle"
state_lock = threading.Lock()


class KAI_GUI:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("KAI Avatar")
        self.root.overrideredirect(True)
        self.root.attributes("-topmost", True)
        self.root.configure(bg="black")
        self.root.geometry("260x360+40+200")

        # Avatar label
        self.label = tk.Label(self.root, bg="black")
        self.label.pack()

        # Dictionary of animations
        self.animations = {}

        # Load GIFs
        self.load_animation("idle", "assets/idle.gif")
        self.load_animation("talk", "assets/talk.gif")

        # Animation looping thread
        self.running = True
        threading.Thread(target=self.animate, daemon=True).start()

    def load_animation(self, name, path):
        if not os.path.exists(path):
            print(f"⚠ Missing file: {path}")
            return

        frames = []
        gif = Image.open(path)

        for frame in ImageSequence.Iterator(gif):
            frame = frame.convert("RGBA")
            frame = frame.resize((240, 330))
            frames.append(ImageTk.PhotoImage(frame))

        self.animations[name] = frames

    def animate(self):
        idx = 0
        while self.running:
            with state_lock:
                state = CURRENT_STATE

            frames = self.animations.get(state, self.animations["idle"])

            try:
                self.label.config(image=frames[idx])
            except:
                pass

            idx = (idx + 1) % len(frames)
            time.sleep(0.09)

    def start(self):
        """Must run on main thread"""
        self.root.mainloop()


gui_instance = None


def start_gui():
    """Start GUI safely in MAIN THREAD"""
    global gui_instance

    if gui_instance is None:
        gui_instance = KAI_GUI()
        print("🎀 GUI Created")
    gui_instance.start()   # Runs in MAIN THREAD


def set_talking(is_talking):
    global CURRENT_STATE
    with state_lock:
        CURRENT_STATE = "talk" if is_talking else "idle"
