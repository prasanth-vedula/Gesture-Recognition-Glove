import tensorflow as tf
import os
# -----------------------------
# Project Paths
# -----------------------------

MODEL_FOLDER = "../model"

KERAS_MODEL = os.path.join(
    MODEL_FOLDER,
    "gesture_model.keras"
)

INT8_MODEL = os.path.join(
    MODEL_FOLDER,
    "gesture_model_int8.tflite"
)
print("="*60)
print("Loading Keras Model")
print("="*60)

model = tf.keras.models.load_model(
    KERAS_MODEL
)

print("Model Loaded Successfully")
converter = tf.lite.TFLiteConverter.from_keras_model(
    model
)
converter.optimizations = [
    tf.lite.Optimize.DEFAULT
]
tflite_model = converter.convert()

print("INT8 Conversion Completed")
with open(
    INT8_MODEL,
    "wb"
) as file:

    file.write(tflite_model)

print("\nINT8 Model Saved Successfully")

print(INT8_MODEL)

