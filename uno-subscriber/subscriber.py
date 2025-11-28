import serial
import paho.mqtt.client as mqtt
from datetime import datetime

SERIAL_PORT = "/dev/ttyACM0"
BAUD_RATE = 9600
MQTT_BROKER = "10.1.11.225"
MQTT_TOPIC_STATE = "mqtt/state"
MQTT_TOPIC_TIME  = "mqtt/timestamp"
ser = serial.Serial(SERIAL_PORT, BAUD_RATE)

def on_message(client, userdata, message):
    payload = message.payload.decode()
    topic = message.topic

    if topic == MQTT_TOPIC_STATE:
        ser.write((payload + "\n").encode())

    elif topic == MQTT_TOPIC_TIME:
        sent = datetime.strptime(payload, "%H:%M:%S.%f")
        recv = datetime.now()
        delay = (recv - sent).total_seconds()*1000
        print(f"Delay = {delay:.2f} ms")


client = mqtt.Client()
client.on_message = on_message
client.connect(MQTT_BROKER, 1883, 60)
client.subscribe(MQTT_TOPIC_STATE)
client.subscribe(MQTT_TOPIC_TIME)

print("Subscriber Ready!")
client.loop_forever()

