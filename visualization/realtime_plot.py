import tkinter as tk
import random
import time
# ---------------------------------------
# Create Main Window
# ---------------------------------------

window = tk.Tk()

window.title("TinyML Gesture Recognition")

window.geometry("700x500")
title = tk.Label(
    window,
    text="TinyML Gesture Recognition Dashboard",
    font=("Arial", 18, "bold")
)

title.pack(pady=20)
gesture_label = tk.Label(
    window,
    text="Gesture : Waiting...",
    font=("Arial", 16)
)

gesture_label.pack(pady=10)
confidence_label = tk.Label(
    window,
    text="Confidence : 0%",
    font=("Arial", 16)
)

confidence_label.pack(pady=10)
sensor_label = tk.Label(
    window,
    text="Sensor Values",
    font=("Courier New", 14),
    justify="left"
)

sensor_label.pack(pady=20)
GESTURES = [
    "Wave Left",
    "Wave Right",
    "Circle",
    "Shake",
    "Double Tap"
]
def update_dashboard():

    gesture = random.choice(GESTURES)

    confidence = random.randint(90, 100)

    ax = round(random.uniform(-4, 4), 2)
    ay = round(random.uniform(5, 10), 2)
    az = round(random.uniform(8, 11), 2)

    gx = round(random.uniform(-200, 200), 2)
    gy = round(random.uniform(-200, 200), 2)
    gz = round(random.uniform(-200, 200), 2)

    gesture_label.config(
        text=f"Gesture : {gesture}"
    )

    confidence_label.config(
        text=f"Confidence : {confidence}%"
    )

    sensor_label.config(
        text=
        f"AX : {ax}\n"
        f"AY : {ay}\n"
        f"AZ : {az}\n"
        f"GX : {gx}\n"
        f"GY : {gy}\n"
        f"GZ : {gz}"
    )

    window.after(1000, update_dashboard)
    print("Dashboard updating...")
update_dashboard()

window.mainloop()