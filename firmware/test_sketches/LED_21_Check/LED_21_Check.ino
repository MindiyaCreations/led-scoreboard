#include <FastLED.h>

CRGB score1[60];
CRGB score2[60];
CRGB score3[60];
CRGB score4[60];
CRGB score5[60];
CRGB score6[60];
CRGB score7[60];
CRGB name1[96];
CRGB name2[96];
CRGB name3[96];
CRGB name4[96];
CRGB name5[96];
CRGB name6[96];
CRGB name7[96];
CRGB ad1[96];
CRGB ad2[96];
CRGB ad3[96];
CRGB ad4[96];
CRGB ad5[96];
CRGB ad6[96];
CRGB ad7[96];

char Display[96][5];
void setup() {
  Display[95][4] = 'a';
  Serial.begin(9600);
  FastLED.addLeds<WS2812, 22, GRB>(score1, 60);
  FastLED.addLeds<WS2812, 23, GRB>(score2, 60);
  FastLED.addLeds<WS2812, 24, GRB>(score3, 60);
  FastLED.addLeds<WS2812, 25, GRB>(score4, 60);
  FastLED.addLeds<WS2812, 26, GRB>(score5, 60);
  FastLED.addLeds<WS2812, 27, GRB>(score6, 60);
  FastLED.addLeds<WS2812, 28, GRB>(score7, 60);
  FastLED.addLeds<WS2812, 29, GRB>(name1, 96);
  FastLED.addLeds<WS2812, 30, GRB>(name2, 96);
  FastLED.addLeds<WS2812, 31, GRB>(name3, 96);
  FastLED.addLeds<WS2812, 32, GRB>(name4, 96);
  FastLED.addLeds<WS2812, 33, GRB>(name5, 96);
  FastLED.addLeds<WS2812, 34, GRB>(name6, 96);
  FastLED.addLeds<WS2812, 35, GRB>(name7, 96);
  FastLED.addLeds<WS2812, 36, GRB>(ad1, 150);
  FastLED.addLeds<WS2812, 37, GRB>(ad2, 150);
  FastLED.addLeds<WS2812, 38, GRB>(ad3, 150);
  FastLED.addLeds<WS2812, 39, GRB>(ad4, 150);
  FastLED.addLeds<WS2812, 40, GRB>(ad5, 150);
  FastLED.addLeds<WS2812, 41, GRB>(ad6, 150);
  FastLED.addLeds<WS2812, 42, GRB>(ad7, 150);
}

void loop() {
  Serial.println(millis());
  for (int i = 0; i < 60; i++) {
    score1[i] = CRGB(0, 255, 255);
  }
  for (int i = 0; i < 60; i++) {
    score2[i] = CRGB(255, 0, 255);
  }
  for (int i = 0; i < 60; i++) {
    score3[i] = CRGB(255, 255, 0);
  }
  for (int i = 0; i < 60; i++) {
    score4[i] = CRGB(0, 255, 255);
  }
  for (int i = 0; i < 60; i++) {
    score5[i] = CRGB(255, 0, 255);
  }
  for (int i = 0; i < 60; i++) {
    score6[i] = CRGB(255, 255, 0);
  }
  for (int i = 0; i < 60; i++) {
    score7[i] = CRGB(0, 255, 255);
  }
  for (int i = 0; i < 96; i++) {
    name1[i] = CRGB(255, 255, 255);
  }
  for (int i = 0; i < 96; i++) {
    name2[i] = CRGB(255, 255, 255);
  }
  for (int i = 0; i < 96; i++) {
    name3[i] = CRGB(255, 255, 255);
  }
  for (int i = 0; i < 96; i++) {
    name4[i] = CRGB(255, 255, 255);
  }
  for (int i = 0; i < 96; i++) {
    name5[i] = CRGB(255, 255, 255);
  }
  for (int i = 0; i < 96; i++) {
    name6[i] = CRGB(255, 255, 255);
  }
  for (int i = 0; i < 96; i++) {
    name7[i] = CRGB(255, 255, 255);
  }
  for (int i = 0; i < 96; i++) {
    ad1[i] = CRGB(255, 255, 255);
  }
  for (int i = 0; i < 96; i++) {
    ad2[i] = CRGB(255, 255, 255);
  }
  for (int i = 0; i < 96; i++) {
    ad3[i] = CRGB(255, 255, 255);
  }
  for (int i = 0; i < 96; i++) {
    ad4[i] = CRGB(255, 255, 255);
  }
  for (int i = 0; i < 96; i++) {
    ad5[i] = CRGB(255, 255, 255);
  }
  for (int i = 0; i < 96; i++) {
    ad6[i] = CRGB(255, 255, 255);
  }
  for (int i = 0; i < 96; i++) {
    ad7[i] = CRGB(255, 255, 255);
  }
  Serial.println(millis());
  FastLED.show();
}
