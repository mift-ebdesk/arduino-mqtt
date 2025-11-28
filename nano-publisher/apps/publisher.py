import serial
import paho.mqtt.client as mqtt
from datetime import datetime

SERIAL_PORT = "COM5"      
BAUD_RATE = 9600
MQTT_BROKER = "10.1.11.225"
MQTT_TOPIC_STATE = "mqtt/state"
MQTT_TOPIC_TIME  = "mqtt/timestamp"

ser = serial.Serial(SERIAL_PORT, BAUD_RATE)
client = mqtt.Client()
client.connect(MQTT_BROKER, 1883, 60)

print("Publisher Ready!")

while True:
    client.loop(timeout=0.1)

    try:
        line = ser.readline().decode().strip()
        timestamp = datetime.now().strftime("%H:%M:%S.%f")
        payload = f"{timestamp}, {line}"
        
        client.publish(MQTT_TOPIC_STATE, line)
        client.publish(MQTT_TOPIC_TIME, timestamp)
        print("Publish:", payload)

    except Exception as e:
        print("Error:", e)