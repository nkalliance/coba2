#include <Wire.h>

const uint8_t MPU = 0x68; //alamat I2C MPU6050

void setup() {
  Serial.begin(9600); // Inisialisasi komunikasi serial
  Wire.begin(); // Inisialisasi I2C
  Wire.beginTransmission(MPU); // Mulai komunikasi dengan MPU6050
  Wire.write(0x6B); // Register power management
  Wire.write(0); // Matikan sleep mode
  Wire.endTransmission(); // Akhiri komunikasi
}

int16_t readWord(uint8_t reg) { // Fungsi untuk membaca dua byte data
  Wire.beginTransmission(MPU); // Mulai komunikasi dengan MPU6050
  Wire.write(reg); // Alamat register yang akan dibaca
  Wire.endTransmission(false); // Akhiri komunikasi tanpa menghentikan I2C
  Wire.requestFrom(MPU, 2, true); // Minta 2 byte data dari register
  return (Wire.read() << 8) | Wire.read(); // Gabungkan dua byte menjadi satu nilai 16-bit
}

void loop() {
  int16_t ax = readWord(0x3B); // Membaca data akselerometer
  int16_t ay = readWord(0x3D); 
  int16_t az = readWord(0x3F);
  int16_t gx = readWord(0x43); // Membaca data gyroskop
  int16_t gy = readWord(0x45);
  int16_t gz = readWord(0x47);

  Serial.print("ACC: ");
  Serial.print(ax); Serial.print(",");
  Serial.print(ay); Serial.print(",");
  Serial.print(az); Serial.print(" / GYRO: ");
  Serial.print(gx); Serial.print(",");
  Serial.print(gy); Serial.print(",");
  Serial.println(gz);

  delay(100); // Tunggu 100 ms sebelum pembacaan berikutnya
}
