// config.example.h: template for private settings.
//
// The firmware does NOT use any of these yet. Cherry is offline only: no Wi-Fi, no Bluetooth,
// no API keys on the device. This file is here for the planned home-server stage.
//
// When that stage comes:
//   1. Copy this file to config.h in the same folder (firmware/include/).
//   2. Put your real values in config.h.
//   3. config.h is listed in .gitignore, so it never gets committed. Only this example is.
#pragma once

#define CHERRY_WIFI_SSID      "your-wifi-name"
#define CHERRY_WIFI_PASSWORD  "your-wifi-password"
#define CHERRY_SERVER_URL     "http://192.168.1.10:8080"   // the home server on your own network
#define CHERRY_DEVICE_TOKEN   "change-me"                  // shared secret between stick and home server
