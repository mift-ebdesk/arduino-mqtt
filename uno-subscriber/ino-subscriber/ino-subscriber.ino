void setup() {
  Serial.begin(9600);
  pinMode(LED_BUILTIN, OUTPUT);
}

void loop() {
  if(Serial.available() > 0){
    int data = Serial.parseInt();
    subscriber(data);
  }
}

void subscriber(int state) {
  digitalWrite(LED_BUILTIN, state);
}