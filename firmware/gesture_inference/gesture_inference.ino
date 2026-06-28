#include <Arduino.h>
#include <Wire.h>

#include "mpu6050.h"
#include "model_data.h"

// TensorFlow Lite Micro
#include <TensorFlowLite.h>
#include <tensorflow/lite/micro/all_ops_resolver.h>
#include <tensorflow/lite/micro/micro_interpreter.h>
#include <tensorflow/lite/schema/schema_generated.h>
#include <tensorflow/lite/version.h>
// --------------------------------------------
// TensorFlow Lite Objects
// --------------------------------------------

const tflite::Model* model = nullptr;

tflite::MicroInterpreter* interpreter = nullptr;

TfLiteTensor* input = nullptr;

TfLiteTensor* output = nullptr;
// --------------------------------------------
// Tensor Arena
// --------------------------------------------

constexpr int TENSOR_ARENA_SIZE = 20 * 1024;

uint8_t tensor_arena[TENSOR_ARENA_SIZE];
// --------------------------------------------
// Arduino Setup
// --------------------------------------------

void setup()
{
    Serial.begin(115200);

    Wire.begin();

    Serial.println();
    Serial.println("==============================");
    Serial.println("TinyML Gesture Recognition");
    Serial.println("==============================");
    // --------------------------------------------
// Load TensorFlow Lite Model
// --------------------------------------------

model = tflite::GetModel(gesture_model);

if (model->version() != TFLITE_SCHEMA_VERSION)
{
    Serial.println("Model Version Mismatch");

    while (true);
}

Serial.println("TensorFlow Lite Model Loaded");
// --------------------------------------------
// TensorFlow Resolver
// --------------------------------------------

static tflite::AllOpsResolver resolver;
// --------------------------------------------
// Create Interpreter
// --------------------------------------------

static tflite::MicroInterpreter static_interpreter(

    model,

    resolver,

    tensor_arena,

    TENSOR_ARENA_SIZE

);

interpreter = &static_interpreter;
// --------------------------------------------
// Allocate Memory
// --------------------------------------------

TfLiteStatus allocate_status =
    interpreter->AllocateTensors();

if (allocate_status != kTfLiteOk)
{
    Serial.println("Tensor Allocation Failed");

    while (true);
}

Serial.println("Tensor Allocation Successful");
// --------------------------------------------
// Input & Output Tensors
// --------------------------------------------

input = interpreter->input(0);

output = interpreter->output(0);

Serial.println("Input Tensor Ready");

Serial.println("Output Tensor Ready");
// --------------------------------------------
// Initialize MPU6050
// --------------------------------------------

MPU6050_Init();

Serial.println("MPU6050 Initialized");

Serial.println("System Ready");
}
// --------------------------------------------
// Main Loop
// --------------------------------------------

void loop()
{

    MPUData sensor;

    MPU6050_Read(sensor);
    // --------------------------------------------
// Copy Sensor Data to Input Tensor
// --------------------------------------------

input->data.f[0] = sensor.ax;

input->data.f[1] = sensor.ay;

input->data.f[2] = sensor.az;

input->data.f[3] = sensor.gx;

input->data.f[4] = sensor.gy;

input->data.f[5] = sensor.gz;
// --------------------------------------------
// Run AI Inference
// --------------------------------------------

TfLiteStatus invoke_status = interpreter->Invoke();

if (invoke_status != kTfLiteOk)
{
    Serial.println("Inference Failed");

    delay(1000);

    return;
}
// --------------------------------------------
// Read Prediction
// --------------------------------------------

int predicted_class = 0;

float highest_probability = output->data.f[0];

for (int i = 1; i < 5; i++)
{
    if (output->data.f[i] > highest_probability)
    {
        highest_probability = output->data.f[i];

        predicted_class = i;
    }
}