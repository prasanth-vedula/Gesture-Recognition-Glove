import csv
import random
import os
GESTURES = [
    "Wave Left",
    "Wave Right",
    "Circle",
    "Shake",
    "Double Tap"
]
OUTPUT_FOLDER = "../dataset"

OUTPUT_FILE = os.path.join(
    OUTPUT_FOLDER,
    "gesture_dataset.csv"
)
os.makedirs(
    OUTPUT_FOLDER,
    exist_ok=True
)
def generate_sensor_data(gesture):

    if gesture == "Wave Left":
        ax = random.uniform(-4.5, -2.0)
        ay = random.uniform(5.0, 8.5)
        az = random.uniform(8.8, 10.2)
        gx = random.uniform(-220, -120)
        gy = random.uniform(40, 120)
        gz = random.uniform(-40, 40)

    elif gesture == "Wave Right":
        ax = random.uniform(2.0, 4.5)
        ay = random.uniform(5.0, 8.5)
        az = random.uniform(8.8, 10.2)
        gx = random.uniform(120, 220)
        gy = random.uniform(40, 120)
        gz = random.uniform(-40, 40)

    elif gesture == "Circle":
        ax = random.uniform(-2.0, 2.0)
        ay = random.uniform(-2.0, 2.0)
        az = random.uniform(9.0, 10.0)
        gx = random.uniform(150, 250)
        gy = random.uniform(150, 250)
        gz = random.uniform(80, 150)

    elif gesture == "Shake":
        ax = random.uniform(-8.0, 8.0)
        ay = random.uniform(-8.0, 8.0)
        az = random.uniform(6.5, 12.0)
        gx = random.uniform(-300, 300)
        gy = random.uniform(-300, 300)
        gz = random.uniform(-300, 300)

    else:
        ax = random.uniform(-1.0, 1.0)
        ay = random.uniform(-1.0, 1.0)
        az = random.uniform(9.2, 9.9)
        gx = random.uniform(-40, 40)
        gy = random.uniform(-40, 40)
        gz = random.uniform(-40, 40)

    return [
        round(ax,2),
        round(ay,2),
        round(az,2),
        round(gx,2),
        round(gy,2),
        round(gz,2)
    ]
with open(
    OUTPUT_FILE,
    "w",
    newline=""
) as file:

    writer = csv.writer(file)

    writer.writerow([
        "ax",
        "ay",
        "az",
        "gx",
        "gy",
        "gz",
        "gesture"
    ])

    for gesture in GESTURES:

        for _ in range(200):

            sensor = generate_sensor_data(gesture)

            writer.writerow(sensor + [gesture])

print("=" * 50)
print("Gesture Dataset Generated Successfully")
print("Location :", OUTPUT_FILE)
print("Total Samples :", len(GESTURES) * 200)
print("=" * 50)