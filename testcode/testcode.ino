#include <Servo.h>

Servo myServo;  // create servo object

void setup() {
  myServo.attach(9);  // attach servo signal pin to pin 9
}

void loop() {
  myServo.write(0);    // move to 0 degrees
  delay(1000);         // wait 1 second
  myServo.write(90);   // move to 90 degrees
  delay(1000);         // wait 1 second
  myServo.write(180);  // move to 180 degrees
  delay(1000);         // wait 1 second
}
