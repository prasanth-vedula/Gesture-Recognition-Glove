#include "mpu6050.h"

// --------------------------------------------
// Initialize MPU6050
// --------------------------------------------

void MPU6050_Init()
{
    Wire.beginTransmission(MPU6050_ADDRESS);

    Wire.write(PWR_MGMT_1);

    Wire.write(0);

    Wire.endTransmission();

    Serial.println("MPU6050 Wakeup Completed");
}