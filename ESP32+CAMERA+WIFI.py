#include <WiFi.h>

const char* ssid = "R@mya";
const char* password = "123123123a";

WiFiClient client;
const char* host = "192.168.1.100";   // PC IP
const int port = 5000;

void setup() {
  Serial.begin(115200);

  WiFi.begin(ssid, password);
  Serial.print("Connecting WiFi");

  while (WiFi.status() != WL_CONNECTED) {
    delay(500);
    Serial.print(".");
  }

  Serial.println("Connected");

  if (!client.connect(host, port)) {
    Serial.println("Connection to PC failed");
    return;
  }
}

void loop() {

  // Simulated camera frame data
  int frameData[10] = {10,20,30,40,50,60,70,80,90,100};

  client.write((uint8_t*)frameData, sizeof(frameData));

  Serial.println("Frame sent");

  delay(1000);
}