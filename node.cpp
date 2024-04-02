#include <Wire.h>
#include <Servo.h>

const int MPU = 0x68; // I2C address of MPU6050

int16_t AcX, AcY, AcZ, Tmp, GyX, GyY, GyZ; // Variables for raw sensor data
float gyroXangle, gyroYangle, gyroZangle; // Gyroscope angle calculated using integration

// Kalman filter variables
float Q_angle = 0.001; // Process noise variance for the accelerometer
float Q_gyro = 0.003; // Process noise variance for the gyro
float R_angle = 0.03; // Measurement noise variance
float dt = 0.01; // Time interval in seconds
float C_0 = 1.0;
float Q_bias = 0.0;
float angle_err;
float PCt_0, PCt_1, E;
float K_0, K_1, t_0, t_1;

const int LED_PIN = D0; // Define LED pin
const int SERVO_PIN = D6; // Define servo pin
Servo servo; // Create a servo object

unsigned long lastMillis = 0;
int spikeCounter = 0;

void setup() {
  Serial.begin(9600); // Initialize serial communication
  Wire.begin(); // Initialize I2C communication
  pinMode(LED_PIN, OUTPUT); // Initialize LED pin as output
  servo.attach(SERVO_PIN); // Attach servo to pin D6

  Wire.beginTransmission(MPU); // Start communication with MPU6050
  Wire.write(0x6B); // PWR_MGMT_1 register
  Wire.write(0); // Set to zero (wakes up the MPU6050)
  Wire.endTransmission(true);
}

void loop() {
  Wire.beginTransmission(MPU); // Begin transmission to MPU6050
  Wire.write(0x3B); // Start with register 0x3B (ACCEL_XOUT_H)
  Wire.endTransmission(false);
  Wire.requestFrom(MPU, 14, true); // Request 14 bytes of data from MPU6050

  // Read accelerometer data (6 bytes)
  AcX = Wire.read() << 8 | Wire.read(); // Combine high and low bytes
  AcY = Wire.read() << 8 | Wire.read();
  AcZ = Wire.read() << 8 | Wire.read();

  // Read temperature data (2 bytes)
  Tmp = Wire.read() << 8 | Wire.read();

  // Read gyroscope data (6 bytes)
  GyX = Wire.read() << 8 | Wire.read();
  GyY = Wire.read() << 8 | Wire.read();
  GyZ = Wire.read() << 8 | Wire.read();

  // Convert gyroscope data to degrees per second
  float rate_gyroX = GyX / 131.0; // Sensitivity: 131 LSB/Â°/s
  float rate_gyroY = GyY / 131.0;
  float rate_gyroZ = GyZ / 131.0;

  // Check if there is a sudden change in gyroscope data
  float gyroChangePercentage = 3.5; // Define threshold percentage change
  if (abs(rate_gyroX) > gyroChangePercentage || abs(rate_gyroY) > gyroChangePercentage || abs(rate_gyroZ) > gyroChangePercentage) {
    unsigned long currentMillis = millis();
    if (currentMillis - lastMillis < 1000) {
      spikeCounter++;
    } else {
      spikeCounter = 1;
    }

    if (spikeCounter > 5) {
      digitalWrite(LED_PIN, HIGH); // Turn on LED
      servo.write(120); // Move servo to 90 degrees
      Serial.println("1"); // Print "1" when sudden motion detected
      delay(5000); // Delay to keep LED and servo on for 5 seconds
    }
    lastMillis = currentMillis;
  } else {
    digitalWrite(LED_PIN, LOW); // Turn off LED
    servo.write(0); // Move servo to 0 degrees
    Serial.println("0"); // Print "0" when no sudden motion detected
    spikeCounter = 0; // Reset spike counter
  }

  delay(10); // Adjust delay as needed for your application
}