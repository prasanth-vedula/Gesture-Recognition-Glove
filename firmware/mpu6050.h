#ifndef MPU6050_H
#define MPU6050_H

#include <Arduino.h>
#include <Wire.h>

// I2C Address
#define MPU6050_ADDRESS 0x68

// Register Addresses
#define PWR_MGMT_1   0x6B
#define ACCEL_XOUT_H 0x3B
#define GYRO_XOUT_H  0x43

// Structure to store sensor values
struct MPUData
{
    float ax;
    float ay;
    float az;

    float gx;
    float gy;
    float gz;
};

// Function Prototypes
void MPU6050_Init();

void MPU6050_Read(MPUData &data);

#endif