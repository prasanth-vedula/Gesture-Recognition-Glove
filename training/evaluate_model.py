import os
import pickle

import pandas as pd
import numpy as np

import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.preprocessing import StandardScaler

from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)

import tensorflow as tf
# ----------------------------------
# Project Paths
# ----------------------------------

MODEL_FOLDER = "../model"

DATASET_PATH = "../dataset/gesture_dataset.csv"

MODEL_PATH = os.path.join(
    MODEL_FOLDER,
    "gesture_model.keras"
)

SCALER_PATH = os.path.join(
    MODEL_FOLDER,
    "scaler.pkl"
)

ENCODER_PATH = os.path.join(
    MODEL_FOLDER,
    "label_encoder.pkl"
)
print("=" * 60)
print("Loading Trained Model...")
print("=" * 60)

model = tf.keras.models.load_model(
    MODEL_PATH
)

print("Model Loaded Successfully")

with open(SCALER_PATH, "rb") as file:
    scaler = pickle.load(file)

print("Scaler Loaded Successfully")

with open(ENCODER_PATH, "rb") as file:
    encoder = pickle.load(file)

print("Label Encoder Loaded Successfully")
# ----------------------------------
# Load Dataset
# ----------------------------------

print("\n")
print("=" * 60)
print("Loading Dataset...")
print("=" * 60)

df = pd.read_csv(DATASET_PATH)

print(df.head())

print("\nDataset Shape :", df.shape)
# ----------------------------------
# Features and Labels
# ----------------------------------

X = df[[
    "ax",
    "ay",
    "az",
    "gx",
    "gy",
    "gz"
]]

y = df["gesture"]

print("\nFeature Shape :", X.shape)
print("Label Shape :", y.shape)
# ----------------------------------
# Encode Labels
# ----------------------------------

y_encoded = encoder.transform(y)

print("\nEncoded Successfully")
# ----------------------------------
# Train Test Split
# ----------------------------------

X_train, X_test, y_train, y_test = train_test_split(

    X,

    y_encoded,

    test_size=0.20,

    random_state=42

)

print("\nTesting Samples :", len(X_test))
# ----------------------------------
# Normalize Test Data
# ----------------------------------

X_test = scaler.transform(X_test)

print("Scaling Completed Successfully")
# ----------------------------------
# Predict Gestures
# ----------------------------------

print("\n")
print("=" * 60)
print("Predicting Test Dataset...")
print("=" * 60)

predictions = model.predict(X_test)

predicted_labels = np.argmax(
    predictions,
    axis=1
)

print("Prediction Completed Successfully")
# ----------------------------------
# Calculate Accuracy
# ----------------------------------

from sklearn.metrics import accuracy_score

accuracy = accuracy_score(
    y_test,
    predicted_labels
)

print("\n")
print("=" * 60)
print("MODEL ACCURACY")
print("=" * 60)

print("Accuracy : {:.2f}%".format(
    accuracy * 100
))
# ----------------------------------
# Decode Predictions
# ----------------------------------

predicted_names = encoder.inverse_transform(
    predicted_labels
)

actual_names = encoder.inverse_transform(
    y_test
)

print("\nFirst 10 Predictions\n")

for i in range(10):

    print(
        "Actual :",
        actual_names[i],
        "| Predicted :",
        predicted_names[i]
    )

# ----------------------------------
# Classification Report
# ----------------------------------

print("\n")
print("=" * 60)
print("CLASSIFICATION REPORT")
print("=" * 60)

print(
    classification_report(
        y_test,
        predicted_labels,
        target_names=encoder.classes_
    )
)
# ----------------------------------
# Confusion Matrix
# ----------------------------------

cm = confusion_matrix(

    y_test,

    predicted_labels

)

print("\nConfusion Matrix\n")

print(cm)
# ----------------------------------
# Plot Confusion Matrix
# ----------------------------------

plt.figure(figsize=(8,8))

plt.imshow(cm)

plt.title("Gesture Recognition Confusion Matrix")

plt.colorbar()

plt.xticks(

    range(len(encoder.classes_)),

    encoder.classes_,

    rotation=45

)

plt.yticks(

    range(len(encoder.classes_)),

    encoder.classes_

)

plt.xlabel("Predicted")

plt.ylabel("Actual")

plt.tight_layout()

plt.show()
# ----------------------------------
# Save Confusion Matrix
# ----------------------------------

OUTPUT_FOLDER = "../screenshots"

os.makedirs(

    OUTPUT_FOLDER,

    exist_ok=True

)

plt.savefig(

    os.path.join(

        OUTPUT_FOLDER,

        "confusion_matrix.png"

    )

)

print("\nConfusion Matrix Saved Successfully")