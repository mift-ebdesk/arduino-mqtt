void setup() {
  Serial.begin(9600);
  pinMode(LED_BUILTIN, OUTPUT);
}

void loop() {
  publisher(1);
  delay(2000);
  publisher(0);
  delay(2000);
}

void publisher(int state) {
  digitalWrite(LED_BUILTIN, state);
  Serial.println(state);
}