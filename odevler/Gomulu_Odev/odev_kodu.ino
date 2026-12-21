#include <Servo.h>
#include "LiquidCrystal_I2C.h"

#define I2C_ADDR    0x27
#define LCD_COLUMNS 20
#define LCD_LINES   4
#define potas A0

LiquidCrystal_I2C lcd(I2C_ADDR, LCD_COLUMNS, LCD_LINES);
Servo myServo;

int sonAci = -1;

void setup() {
  Serial.begin(9600);
  Serial.println("UART BASLADİ !!! ");

  myServo.attach(9);

  lcd.init();
  lcd.backlight();
  lcd.setCursor(0,0);
  lcd.print("Servo Kontrol");


}

void loop() {

  int pot = analogRead(potas);
  int aci = map(pot, 0, 1023, 0, 180);

  if (aci != sonAci){
    sonAci = aci;
    myServo.write(aci);

    lcd.setCursor(0, 1);
    lcd.print("Aci; ");
    lcd.print(aci);
    lcd.print((char)223);
    lcd.print(" ");
  }
  
  delay(20);
}
