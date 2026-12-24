/*
  AquaSense - ESP32 Touch Sensor MQTT Publisher
  Optional physical client based on lecturer's PDF:
  capacitive touch sensor T0 / GPIO4, threshold 1800.
  Install Arduino library: PubSubClient.
  Set WiFi credentials and broker IP before upload.
*/
#include <WiFi.h>
#include <PubSubClient.h>

const char* WIFI_SSID = "NAMA_WIFI";
const char* WIFI_PASSWORD = "PASSWORD_WIFI";
const char* MQTT_SERVER = "192.168.1.10"; // IP komputer yang menjalankan Docker
const int MQTT_PORT = 1883;
const char* MQTT_TOPIC = "aquasense/monitoring";
#define TOUCH_PIN 4

WiFiClient espClient;
PubSubClient mqtt(espClient);
unsigned long lastPublish = 0;

void connectWiFi() {
  WiFi.mode(WIFI_STA);
  WiFi.begin(WIFI_SSID, WIFI_PASSWORD);
  Serial.print("Menghubungkan WiFi");
  while (WiFi.status() != WL_CONNECTED) {
    delay(500); Serial.print(".");
  }
  Serial.println("\nWiFi terhubung. IP: " + WiFi.localIP().toString());
}

void reconnectMQTT() {
  while (!mqtt.connected()) {
    Serial.print("Menghubungkan MQTT...");
    if (mqtt.connect("AquaSense-ESP32")) {
      Serial.println("terhubung");
    } else {
      Serial.print("gagal, state="); Serial.println(mqtt.state());
      delay(3000);
    }
  }
}

void setup() {
  Serial.begin(115200);
  connectWiFi();
  mqtt.setServer(MQTT_SERVER, MQTT_PORT);
}

void loop() {
  if (WiFi.status() != WL_CONNECTED) connectWiFi();
  if (!mqtt.connected()) reconnectMQTT();
  mqtt.loop();

  if (millis() - lastPublish >= 1000) {
    lastPublish = millis();
    int touchValue = touchRead(TOUCH_PIN);
    const char* status = (touchValue < 1800) ? "TERSENTUH" : "TIDAK TERSENTUH";

    char payload[220];
    snprintf(payload, sizeof(payload),
      "{\"device\":\"ESP32-Touch\",\"nilai_touch\":%d,\"status\":\"%s\","
      "\"suhu_simulasi\":0,\"kelembapan_simulasi\":0}",
      touchValue, status);

    bool sent = mqtt.publish(MQTT_TOPIC, payload);
    Serial.print(payload);
    Serial.println(sent ? " | MQTT TERKIRIM" : " | MQTT GAGAL");
  }
}
