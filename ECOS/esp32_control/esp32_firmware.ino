#include <WiFi.h>
#include <HTTPClient.h>
#include <Arduino_JSON.h> // Make sure to install "Arduino_JSON" library

// ================= CONFIGURATION =================
const char* ssid = "YOUR_WIFI_SSID";
const char* password = "YOUR_WIFI_PASSWORD";

// REPLACE WITH YOUR LAPTOP'S IP ADDRESS (Run 'ipconfig' on Windows to find it)
String serverName = "http://192.168.1.5:8000"; 

// DEVICE CONFIG
// Check Dashboard for ID (e.g. Fan ID 1)
int deviceId = 1; 
String deviceType = "fan"; // "fan" or "light"

// RELAY/LED PIN
const int relayPin = 2; // Built-in LED usually

// =================================================

void setup() {
  Serial.begin(115200);
  pinMode(relayPin, OUTPUT);

  WiFi.begin(ssid, password);
  Serial.println("Connecting to WiFi");
  while (WiFi.status() != WL_CONNECTED) {
    delay(500);
    Serial.print(".");
  }
  Serial.println("\nConnected!");
}

void loop() {
  if (WiFi.status() == WL_CONNECTED) {
    HTTPClient http;
    String url = serverName + "/api/" + deviceType + "/" + String(deviceId) + "/status/";
    
    http.begin(url);
    int httpResponseCode = http.GET();
    
    if (httpResponseCode > 0) {
      String payload = http.getString();
      // Serial.println(payload);
      
      JSONVar myObject = JSON.parse(payload);
      
      if (JSON.typeof(myObject) == "undefined") {
        Serial.println("Parsing input failed!");
        return;
      }
      
      bool isOn = (bool) myObject["is_on"];
      
      if (isOn) {
        digitalWrite(relayPin, HIGH); // Turn ON
        Serial.println("Device is ON");
      } else {
        digitalWrite(relayPin, LOW); // Turn OFF
        Serial.println("Device is OFF");
      }
      
    } else {
      Serial.print("Error code: ");
      Serial.println(httpResponseCode);
    }
    http.end();
  } else {
    Serial.println("WiFi Disconnected");
  }
  
  // Poll every 2 seconds
  delay(2000);
}
