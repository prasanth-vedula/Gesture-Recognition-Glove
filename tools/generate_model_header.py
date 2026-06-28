import os
# ----------------------------------
# Project Paths
# ----------------------------------

MODEL_PATH = "../model/gesture_model_int8.tflite"

OUTPUT_PATH = "../firmware/model_data.h"
print("="*60)
print("Generating model_data.h")
print("="*60)
with open(
    MODEL_PATH,
    "rb"
) as file:

    model = file.read()

print("Model Loaded Successfully")
print()

print("Model Size :", len(model), "bytes")
output = open(
    OUTPUT_PATH,
    "w"
)
output.write("// Auto Generated File\n")

output.write("// TinyML Gesture Model\n\n")
output.write(

    "const unsigned char gesture_model[] = {\n"

)
for i, byte in enumerate(model):

    output.write(

        "0x{:02X},".format(byte)

    )

    if (i + 1) % 12 == 0:

        output.write("\n")
output.write("\n};\n\n")
output.write(

"const unsigned int gesture_model_len = {};".format(

len(model)

)

)
output.close()
print()

print("model_data.h Generated Successfully")

print(OUTPUT_PATH)

print("="*60)