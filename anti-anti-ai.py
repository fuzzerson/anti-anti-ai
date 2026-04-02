import pyautogui
import time
import threading
import tkinter as tk
import random
import string

pyautogui.FAILSAFE = True


typing_thread = None
paused = False
stop_typing = False

def type_with_typos(text):
    global paused, stop_typing
    i = 0
    while i < len(text):
        if stop_typing:
            break
        if paused:
            time.sleep(0.1)
            continue

        char = text[i]

       
        if typo_var.get() and random.random() < typo_slider.get()/100:
            wrong_char = random.choice(string.ascii_lowercase)
            pyautogui.write(wrong_char)
            time.sleep(random.uniform(0.05, 0.2))
            pyautogui.press("backspace")
            time.sleep(random.uniform(0.05, 0.15))

        pyautogui.write(char)
        time.sleep(random.uniform(speed_slider.get()*0.5, speed_slider.get()*1.5))
        i += 1

def start_typing():
    global typing_thread, paused, stop_typing
    stop_typing = False
    paused = False
    text = text_box.get("1.0", tk.END)
    typing_thread = threading.Thread(target=lambda: type_with_typos(text))
    time.sleep(5)
    typing_thread.start()

def pause_resume_typing():
    global paused
    paused = not paused
    pause_button.config(text="Resume Typing" if paused else "Pause Typing")

def stop_typing_func():
    global stop_typing
    stop_typing = True


root = tk.Tk()
root.title("Fuzzerson Software: Anti-Anti-Ai Autotyper")

tk.Label(root, text="Enter text to type:").pack()
text_box = tk.Text(root, height=10, width=50)
text_box.pack()


tk.Label(root, text="Typing speed (seconds per key):").pack()
speed_slider = tk.Scale(root, from_=0.01, to=0.2, resolution=0.01, orient=tk.HORIZONTAL)
speed_slider.set(0.05)
speed_slider.pack()


tk.Label(root, text="Typo frequency (%):").pack()
typo_slider = tk.Scale(root, from_=0, to=50, orient=tk.HORIZONTAL)
typo_slider.set(10)
typo_slider.pack()


typo_var = tk.BooleanVar(value=True)
typo_checkbox = tk.Checkbutton(root, text="Enable human typing mode (typos)", variable=typo_var)
typo_checkbox.pack()


start_button = tk.Button(root, text="Start Typing (5s to get to writing window)", command=start_typing)
start_button.pack(pady=5)

pause_button = tk.Button(root, text="Pause Typing", command=pause_resume_typing)
pause_button.pack(pady=5)

stop_button = tk.Button(root, text="Stop Typing", command=stop_typing_func)
stop_button.pack(pady=5)

root.mainloop()