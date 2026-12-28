#include <FastLED.h>

CRGB score[7][60];
CRGB name[7][96];
CRGB ad[7][126];

#include <EtherCard.h>
#define TCP_FLAGS_FIN_V 1 //as declared in net.h
#define TCP_FLAGS_ACK_V 0x10 //as declared in net.h
static byte myip[] = { 10, 0, 0, 1 };
static byte gwip[] = { 10, 0, 0, 10 };
static byte mymac[] = { 0x74, 0x69, 0x69, 0x2D, 0x30, 0x39 };
byte Ethernet::buffer[500]; // tcp ip send and receive buffer
char * LedPos[21];
byte col = 0;
byte row = 0;
byte led = 0;
byte gotdata = 0;
byte firstdata = 0;
byte firstdatas = 0;
int runtimes = 0;
const char page[] PROGMEM = "A";
word len;
word pos;
char* data;
byte speed;
byte setspeed = 0;
byte lastendad = 0;

void setup() {
  // Change 'SS' to your Slave Select pin, if you arn't using the default pin
  Serial.begin(2000000);
//     FastLED.addLeds<WS2812, 9, GRB>(ad[0], 126);//9  6  7  4  5  2  3
//    FastLED.addLeds<WS2812, 6, GRB>(ad[1], 126);
//    FastLED.addLeds<WS2812, 7, GRB>(ad[2], 126);
//    FastLED.addLeds<WS2812, 4, GRB>(ad[3], 126);
//    FastLED.addLeds<WS2812, 5, GRB>(ad[4], 126);
//    FastLED.addLeds<WS2812, 2, GRB>(ad[5], 126);
//    FastLED.addLeds<WS2812, 3, GRB>(ad[6], 126);
  FastLED.addLeds<WS2812, 14, GRB>(ad[0], 126);
  FastLED.addLeds<WS2812, 15, GRB>(ad[1], 126);
  FastLED.addLeds<WS2812, 12, GRB>(ad[2], 126);
  FastLED.addLeds<WS2812, 13, GRB>(ad[3], 126);
  FastLED.addLeds<WS2812, 10, GRB>(ad[4], 126);
  FastLED.addLeds<WS2812, 11, GRB>(ad[5], 126);
  FastLED.addLeds<WS2812, 8, GRB>(ad[6], 126);
  FastLED.addLeds<WS2812, 23, GRB>(score[0], 60);
  FastLED.addLeds<WS2812, 20, GRB>(score[1], 60);
  FastLED.addLeds<WS2812, 21, GRB>(score[2], 60);
  FastLED.addLeds<WS2812, 18, GRB>(score[3], 60);
  FastLED.addLeds<WS2812, 19, GRB>(score[4], 60);
  FastLED.addLeds<WS2812, 16, GRB>(score[5], 60);
  FastLED.addLeds<WS2812, 17, GRB>(score[6], 60);
  FastLED.addLeds<WS2812, 28, GRB>(name[0], 96);
  FastLED.addLeds<WS2812, 29, GRB>(name[1], 96);
  FastLED.addLeds<WS2812, 27, GRB>(name[2], 96);
  FastLED.addLeds<WS2812, 26, GRB>(name[3], 96);
  FastLED.addLeds<WS2812, 24, GRB>(name[4], 96);
  FastLED.addLeds<WS2812, 25, GRB>(name[5], 96);
  FastLED.addLeds<WS2812, 22, GRB>(name[6], 96);
  for (int i = 0; i < 7; i++) {
    LedPos[i] = (char *)  & score[i][0][0];
  }
  for (int i = 7; i < 14; i++) {
    LedPos[i] = (char *)  & name[i - 7][0][0];
  }
  for (int i = 14; i < 21; i++) {
    LedPos[i] = (char *)  & ad[i - 14][0][0];
  }
  ether.begin(sizeof Ethernet::buffer, mymac , 53);
  ether.staticSetup(myip, gwip);
}

void loop() {
  len = ether.packetReceive();
  pos = ether.packetLoop(len);
  // check if valid tcp data is received
  if (pos == 54) {
    data = (char *) Ethernet::buffer + pos;
    if (gotdata == 0) {
      setspeed = 0;
      firstdata = (byte)data[0];
      firstdatas = (byte)data[1];
      Serial.println(firstdata);
      memcpy_P(ether.tcpOffset(), page, sizeof page);
      ether.httpServerReply(sizeof page - 1);
      gotdata = 1;
    }
    if (gotdata == 1) {
      char* data = (char *) Ethernet::buffer + pos;
      data[0] = byte (firstdata);
      gotdata = 2;
      Serial.println(firstdata);
      data[1] = byte(firstdatas);
    }
    for (int i = 0; i < len; i++) {
      if (gotdata == 2) {
        byte ab = (byte)data[i];
        Serial.println("Skipped first Data");
        Serial.println(ab);
        gotdata = 3;
      }
      else {
        runtimes++;
        byte ab = (byte)data[i];
        if (runtimes == 379) {
          col = 0;
          row = 0;
          led = 0;
          gotdata = 0;
          Serial.println(runtimes);
          runtimes = 0;
          break;
        }
        if (firstdata == 0) {
          if (col != 7) {
            if ((row == 17) && (led == 2)) {
              * (LedPos[col + 7] + (row * 3) + led) = ab;
              col++;
              row = 0;
              led = 0;
            }
            else {
              if (led == 2) {
                * (LedPos[col + 7] + (row * 3) + led) = ab;
                led++;
                row++;
                led = 0;
              }
              else {
                * (LedPos[col + 7] + (row * 3) + led) = ab;
                led++;
              }
            }
          }
        }
        if (firstdata == 1) {
          if (col != 7) {
            if ((row == 17) && (led == 2)) {
              * (LedPos[col + 7] + ((row + 18) * 3) + led) = ab;
              col++;
              row = 0;
              led = 0;
            }
            else {
              if (led == 2) {
                * (LedPos[col + 7] + ((row + 18) * 3) + led) = ab;
                led++;
                row++;
                led = 0;
              }
              else {
                * (LedPos[col + 7] + ((row + 18) * 3) + led) = ab;
                led++;
              }
            }
          }
        }
        if (firstdata == 2) {
          if (col != 7) {
            if ((row == 10) && (led == 2)) {
              * (LedPos[col + 7] + ((row + 36) * 3) + led) = ab;
              col++;
              row = 0;
              led = 0;
            }
            else {
              if (led == 2) {
                * (LedPos[col + 7] + ((row + 36) * 3) + led) = ab;
                led++;
                row++;
                led = 0;
              }
              else {
                * (LedPos[col + 7] + ((row + 36) * 3) + led) = ab;
                led++;
              }
            }
          }
        }
        if (firstdata == 3) {
          if (col != 7) {
            if ((row == 17) && (led == 2)) {
              * (LedPos[col + 7] + ((row + 48) * 3) + led) = ab;
              col++;
              row = 0;
              led = 0;
            }
            else {
              if (led == 2) {
                * (LedPos[col + 7] + ((row + 48) * 3) + led) = ab;
                led++;
                row++;
                led = 0;
              }
              else {
                * (LedPos[col + 7] + ((row + 48) * 3) + led) = ab;
                led++;
              }
            }
          }
        }
        if (firstdata == 4) {
          if (col != 7) {
            if ((row == 17) && (led == 2)) {
              * (LedPos[col + 7] + ((row + 66) * 3) + led) = ab;
              col++;
              row = 0;
              led = 0;
            }
            else {
              if (led == 2) {
                * (LedPos[col + 7] + ((row + 66) * 3) + led) = ab;
                led++;
                row++;
                led = 0;
              }
              else {
                * (LedPos[col + 7] + ((row + 66) * 3) + led) = ab;
                led++;
              }
            }
          }
        }
        if (firstdata == 5) {
          if (col != 7) {
            if ((row == 10) && (led == 2)) {
              * (LedPos[col + 7] + ((row + 84) * 3) + led) = ab;
              col++;
              row = 0;
              led = 0;
            }
            else {
              if (led == 2) {
                * (LedPos[col + 7] + ((row + 84) * 3) + led) = ab;
                led++;
                row++;
                led = 0;
              }
              else {
                * (LedPos[col + 7] + ((row + 84) * 3) + led) = ab;
                led++;
              }
            }
          }
        }
        if (firstdata == 6) {
          if (col != 7) {
            if ((row == 10) && (led == 2)) {
              * (LedPos[col] + (row * 3) + led) = ab;
              col++;
              row = 0;
              led = 0;
            }
            else {
              if (led == 2) {
                * (LedPos[col] + (row * 3) + led) = ab;
                led++;
                row++;
                led = 0;
              }
              else {
                * (LedPos[col] + (row * 3) + led) = ab;
                led++;
              }
            }
          }
        }
        if (firstdata == 7) {
          if (col != 7) {
            if ((row == 17) && (led == 2)) {
              * (LedPos[col] + ((row + 12) * 3) + led) = ab;
              col++;
              row = 0;
              led = 0;
            }
            else {
              if (led == 2) {
                * (LedPos[col] + ((row + 12) * 3) + led) = ab;
                led++;
                row++;
                led = 0;
              }
              else {
                * (LedPos[col] + ((row + 12) * 3) + led) = ab;
                led++;
              }
            }
          }
        }
        if (firstdata == 8) {
          if (col != 7) {
            if ((row == 10) && (led == 2)) {
              * (LedPos[col] + ((row + 30) * 3) + led) = ab;
              col++;
              row = 0;
              led = 0;
            }
            else {
              if (led == 2) {
                * (LedPos[col] + ((row + 30) * 3) + led) = ab;
                led++;
                row++;
                led = 0;
              }
              else {
                * (LedPos[col] + ((row + 30) * 3) + led) = ab;
                led++;
              }
            }
          }
        }
        if (firstdata == 9) {
          if (col != 7) {
            if ((row == 17) && (led == 2)) {
              * (LedPos[col] + ((row + 42) * 3) + led) = ab;
              col++;
              row = 0;
              led = 0;
            }
            else {
              if (led == 2) {
                * (LedPos[col] + ((row + 42) * 3) + led) = ab;
                led++;
                row++;
                led = 0;
              }
              else {
                * (LedPos[col] + ((row + 42) * 3) + led) = ab;
                led++;
              }
            }
          }
        }
        if (firstdata == 10) {
          lastendad = 0;
          if (col != 7) {
            if ((row == 17) && (led == 2)) {
              * (LedPos[col + 14] + (row * 3) + led) = ab;
              col++;
              row = 0;
              led = 0;
            }
            else {
              if (led == 2) {
                * (LedPos[col + 14] + (row * 3) + led) = ab;
                led++;
                row++;
                led = 0;
              }
              else {
                * (LedPos[col + 14] + (row * 3) + led) = ab;
                led++;
              }
            }
          }
        }
        if (firstdata == 11) {
          lastendad = 0;
          if (col != 7) {
            if ((row == 17) && (led == 2)) {
              * (LedPos[col + 14] + ((row + 18) * 3) + led) = ab;
              col++;
              row = 0;
              led = 0;
            }
            else {
              if (led == 2) {
                * (LedPos[col + 14] + ((row + 18) * 3) + led) = ab;
                led++;
                row++;
                led = 0;
              }
              else {
                * (LedPos[col + 14] + ((row + 18) * 3) + led) = ab;
                led++;
              }
            }
          }
        }
        if (firstdata == 12) {
          lastendad = 0;
          if (col != 7) {
            if ((row == 17) && (led == 2)) {
              * (LedPos[col + 14] + ((row + 36) * 3) + led) = ab;
              col++;
              row = 0;
              led = 0;
            }
            else {
              if (led == 2) {
                * (LedPos[col + 14] + ((row + 36) * 3) + led) = ab;
                led++;
                row++;
                led = 0;
              }
              else {
                * (LedPos[col + 14] + ((row + 36) * 3) + led) = ab;
                led++;
              }
            }
          }
        }
        if (firstdata == 13) {
          lastendad = 0;
          if (col != 7) {
            if ((row == 17) && (led == 2)) {
              * (LedPos[col + 14] + ((row + 54) * 3) + led) = ab;
              col++;
              row = 0;
              led = 0;
            }
            else {
              if (led == 2) {
                * (LedPos[col + 14] + ((row + 54) * 3) + led) = ab;
                led++;
                row++;
                led = 0;
              }
              else {
                * (LedPos[col + 14] + ((row + 54) * 3) + led) = ab;
                led++;
              }
            }
          }
        }
        if (firstdata == 14) {
          lastendad = 0;
          if (col != 7) {
            if ((row == 17) && (led == 2)) {
              * (LedPos[col + 14] + ((row + 72) * 3) + led) = ab;
              col++;
              row = 0;
              led = 0;
            }
            else {
              if (led == 2) {
                * (LedPos[col + 14] + ((row + 72) * 3) + led) = ab;
                led++;
                row++;
                led = 0;
              }
              else {
                * (LedPos[col + 14] + ((row + 72) * 3) + led) = ab;
                led++;
              }
            }
          }
        }
        if (firstdata == 15) {
          lastendad = 0;
          if (col != 7) {
            if ((row == 17) && (led == 2)) {
              * (LedPos[col + 14] + ((row + 90) * 3) + led) = ab;
              col++;
              row = 0;
              led = 0;
            }
            else {
              if (led == 2) {
                * (LedPos[col + 14] + ((row + 90) * 3) + led) = ab;
                led++;
                row++;
                led = 0;
              }
              else {
                * (LedPos[col + 14] + ((row + 90) * 3) + led) = ab;
                led++;
              }
            }
          }
        }
        if (firstdata == 16) {
          lastendad = 1;
          if (col != 7) {
            if ((row == 17) && (led == 2)) {
              * (LedPos[col + 14] + ((row + 108) * 3) + led) = ab;
              col++;
              row = 0;
              led = 0;
            }
            else {
              if (led == 2) {
                * (LedPos[col + 14] + ((row + 108) * 3) + led) = ab;
                led++;
                row++;
                led = 0;
              }
              else {
                * (LedPos[col + 14] + ((row + 108) * 3) + led) = ab;
                led++;
              }
            }
          }
        }
        if (firstdata == 17) {
          if (setspeed == 1) {
            setspeed = 2;
            lastendad = ab;
            Serial.println(ab);
          }
          if (setspeed == 0) {
            setspeed = 1;
            speed = ab;
            Serial.println(ab);
          }
          //break;
        }
      }
    }
    Serial.println("LastenD");
    Serial.println(lastendad);
    if ((firstdata == 2) || (firstdata == 5) || (firstdata == 7) || (firstdata == 6) || (firstdata == 8) || (firstdata == 9) || (lastendad == 1)) {
      Serial.println();
      Serial.println("UPDATED");
      FastLED.show();
      while (1) {
        len = ether.packetReceive();
        pos = ether.packetLoop(len);
        // check if valid tcp data is received
        if (pos == 54) {
          break;
        }
        Scroll();
        if ((speed <= 248) && (speed > 166)) {
          int speeda = map(speed, 248, 166, 0, 50);
          Serial.println(speed);
          Serial.println(speeda);
          delay(speeda);
        }
        else if ((speed <= 166) && (speed > 151)) {
          int speeda = map(speed, 166, 151, 50, 100);
          Serial.println(speed);
          Serial.println(speeda);
          delay(speeda);
        }
        else if ((speed <= 151) && (speed > 55)) {
          int speeda = map(speed, 151, 55, 100, 250);
          Serial.println(speed);
          Serial.println(speeda);
          delay(speeda);
        }
        else if ((speed <= 55) && (speed > 33)) {
          int speeda = map(speed, 55, 33, 250, 500);
          Serial.println(speed);
          Serial.println(speeda);
          delay(speeda);
        }
        else if ((speed <= 33) && (speed >= 15)) {
          int speeda = map(speed, 33, 15, 500, 1000);
          Serial.println(speed);
          Serial.println(speeda);
          delay(speeda);
        }
      }
    }
  }
}

void Scroll() {
  for (int col = 0; col < 7; col++) {
    byte R = ad[col][0][0];
    byte G = ad[col][0][1];
    byte B = ad[col][0][2];
    for (int i = 0; i < 126; i++) {
      if (i != 125) {
        ad[col][i][0] = ad[col][i + 1][0];
        ad[col][i][1] = ad[col][i + 1][1];
        ad[col][i][2] = ad[col][i + 1][2];
      }
      else {
        ad[col][i][0] = R;
        ad[col][i][1] = G;
        ad[col][i][2] = B;
      }
    }
  }
  Serial.println("Showing ....");
  FastLED.show();
}
