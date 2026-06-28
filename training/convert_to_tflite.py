import os

import tensorflow as tf
# ----------------------------------
# Project Paths
# ----------------------------------

MODEL_FOLDER = "../model"

KERAS_MODEL = os.path.join(
    MODEL_FOLDER,
    "gesture_model.keras"
)

TFLITE_MODEL = os.path.join(
    MODEL_FOLDER,
    "gesture_model.tflite"
)
# ----------------------------------
# Load Keras Model
# ----------------------------------

print("=" * 60)
print("Loading Keras Model")
print("=" * 60)

model = tf.keras.models.load_model(
    KERAS_MODEL
)

print("Model Loaded Successfully")
# ----------------------------------
# Convert to TensorFlow Lite
# ----------------------------------

converter = tf.lite.TFLiteConverter.from_keras_model(
    model
)

tflite_model = converter.convert()

print("TensorFlow Lite Conversion Completed")
# ----------------------------------
# Save TFLite Model
# ----------------------------------

with open(
    TFLITE_MODEL,
    "wb"
) as file:

    file.write(
        tflite_model
    )

print("\nModel Saved Successfully")
print(TFLITE_MODEL)