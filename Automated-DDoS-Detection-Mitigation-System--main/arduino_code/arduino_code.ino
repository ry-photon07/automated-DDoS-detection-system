

int redLED = 8;
int greenLED = 10;
int yellowLED = 9;

void setup() {
  pinMode(redLED, OUTPUT);
  pinMode(greenLED, OUTPUT);
  pinMode(yellowLED, OUTPUT);


  
  Serial.begin(9600);  // start serial communication
}

void loop() {
  if (Serial.available() > 0) {
    char data = Serial.read();

    if (data == '0') {
      // ✅ Normal Traffic → Green ON
      digitalWrite(greenLED, HIGH);
      digitalWrite(redLED, LOW);
      digitalWrite(yellowLED, LOW);

    }
    else if (data == '1') {
      // 🚨 DDoS Attack → Red ON
      digitalWrite(greenLED, LOW);
      digitalWrite(redLED, HIGH);
      digitalWrite(yellowLED, LOW);

    }
    else if (data == '2') {
      // 🚨 DDoS Attack → Red ON
      digitalWrite(greenLED, LOW);
      digitalWrite(redLED, LOW);
      digitalWrite(yellowLED, HIGH);

    }
  }
}