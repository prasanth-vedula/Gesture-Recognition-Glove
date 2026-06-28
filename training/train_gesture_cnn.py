import sys

print(sys.executable)
import os
import pandas as pd
import numpy as np
import pickle

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.preprocessing import StandardScaler

import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense
from tensorflow.keras.utils import to_categorical
# -----------------------------
# Load Dataset
# -----------------------------

DATASET_PATH = "../dataset/gesture_dataset.csv"

print("="*60)
print("Loading Dataset...")
print("="*60)

df = pd.read_csv(DATASET_PATH)

print(df.head())

print("\nDataset Shape :", df.shape)
print("\nColumns Available:")
print(df.columns)
print("\nGesture Classes:")
print(df["gesture"].unique())
# -----------------------------
# Separate Features and Labels
# -----------------------------

X = df[[
    "ax",
    "ay",
    "az",
    "gx",
    "gy",
    "gz"
]]

y = df["gesture"]

# -----------------------------
# Normalize Features
# -----------------------------

scaler = StandardScaler()

X = scaler.fit_transform(X)

print("\nFeatures Shape :", X.shape)
# -----------------------------
# Encode Labels
# -----------------------------

encoder = LabelEncoder()

y_encoded = encoder.fit_transform(y)

print("\nEncoded Labels:")

for gesture, number in zip(
    encoder.classes_,
    range(len(encoder.classes_))
):
    print(gesture, "→", number)
# -----------------------------
# One Hot Encoding
# -----------------------------

y_categorical = to_categorical(y_encoded)

print("\nOne Hot Shape :", y_categorical.shape)
# -----------------------------
# Train Test Split
# -----------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y_categorical,
    test_size=0.20,
    random_state=42,
    stratify=y_encoded
)


print("\nTraining Samples :", len(X_train))
print("Testing Samples :", len(X_test))
print("\nEverything Prepared Successfully")
print("=" * 60)
# -----------------------------
# Build Neural Network
# -----------------------------

model = Sequential([
    
    Dense(
        64,
        activation="relu",
        input_shape=(6,)
    ),

    Dense(
        32,
        activation="relu"
    ),

    Dense(
        5,
        activation="softmax"
    )

])
# -----------------------------
# Compile Model
# -----------------------------

model.compile(

    optimizer="adam",

    loss="categorical_crossentropy",

    metrics=["accuracy"]

)

print("\nModel Compiled Successfully")
# -----------------------------
# Model Summary
# -----------------------------

print("\nNeural Network Summary")

model.summary()
# -----------------------------
# Train Model
# -----------------------------

history = model.fit(

    X_train,

    y_train,

    epochs=30,

    batch_size=16,

    validation_data=(X_test, y_test),

    verbose=1

)
# -----------------------------
# Final Accuracy
# -----------------------------

accuracy = history.history["accuracy"][-1]

val_accuracy = history.history["val_accuracy"][-1]

print("\nTraining Accuracy : {:.2f}%".format(
    accuracy*100
))

print("Validation Accuracy : {:.2f}%".format(
    val_accuracy*100
))
# -----------------------------
# Save Model
# -----------------------------

MODEL_FOLDER = "../model"

os.makedirs(

    MODEL_FOLDER,

    exist_ok=True

)

MODEL_PATH = os.path.join(

    MODEL_FOLDER,

    "gesture_model.keras"

)

model.save(

    MODEL_PATH

)

print("\nModel Saved Successfully")

print(MODEL_PATH)
with open(
    os.path.join(MODEL_FOLDER, "scaler.pkl"),
    "wb"
) as file:
    pickle.dump(scaler, file)
with open(
    os.path.join(MODEL_FOLDER, "label_encoder.pkl"),
    "wb"
) as file:
    pickle.dump(encoder, file)

print("Label Encoder Saved Successfully")

print("Scaler Saved Successfully")
print("\n")
print("="*60)
print("Gesture Recognition AI Training Completed")
print("="*60)
# -----------------------------
# Plot Training Accuracy
# -----------------------------

import matplotlib.pyplot as plt

plt.figure(figsize=(10,5))

plt.plot(
    history.history["accuracy"],
    label="Training Accuracy",
    linewidth=2
)

plt.plot(
    history.history["val_accuracy"],
    label="Validation Accuracy",
    linewidth=2
)

plt.title("Gesture Recognition Accuracy")

plt.xlabel("Epoch")

plt.ylabel("Accuracy")

plt.grid(True)

plt.legend()

plt.show()
# -----------------------------
# Plot Loss Graph
# -----------------------------

plt.figure(figsize=(10,5))

plt.plot(
    history.history["loss"],
    label="Training Loss",
    linewidth=2
)

plt.plot(
    history.history["val_loss"],
    label="Validation Loss",
    linewidth=2
)

plt.title("Gesture Recognition Loss")

plt.xlabel("Epoch")

plt.ylabel("Loss")

plt.grid(True)

plt.legend()

plt.show()
# -----------------------------
# Save Graphs
# -----------------------------

GRAPH_FOLDER = "../screenshots"

os.makedirs(
    GRAPH_FOLDER,
    exist_ok=True
)

plt.figure(figsize=(10,5))

plt.plot(history.history["accuracy"])
plt.plot(history.history["val_accuracy"])

plt.title("Accuracy")

plt.xlabel("Epoch")

plt.ylabel("Accuracy")

plt.legend([
    "Train",
    "Validation"
])

plt.grid(True)

plt.savefig(
    os.path.join(
        GRAPH_FOLDER,
        "accuracy_graph.png"
    )
)

plt.close()
plt.figure(figsize=(10,5))

plt.plot(history.history["loss"])
plt.plot(history.history["val_loss"])

plt.title("Loss")

plt.xlabel("Epoch")

plt.ylabel("Loss")

plt.legend([
    "Train",
    "Validation"
])

plt.grid(True)

plt.savefig(
    os.path.join(
        GRAPH_FOLDER,
        "loss_graph.png"
    )
)

plt.close()

print("\nGraphs Saved Successfully")