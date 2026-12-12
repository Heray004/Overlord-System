from Base.Recognition import Recognition
from OverlordControl.MQTT.mqtt_data import username, pwd, broker
from time import sleep
import paho.mqtt.client as mqtt


class Overlord(Recognition):
    def __init__(self, **kwargs):
        self.OverLordServer = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
        self.OverLordServer.username_pw_set(username, pwd)
        self.OverLordServer.on_connect = self.on_connect
        self.OverLordServer.on_message = self.on_message
        self.OverLordServer.connect(broker, 1883, 60)
        super().__init__(**kwargs)
        self.last_id = 0
        print("Overlord System готов к работе")
        self.OverLordServer.loop_forever()

    def on_connect(self, client, userdata, flags, rc, properties=None):
        self.OverLordServer.subscribe("Overlord/main")

    def on_message(self, client, userdata, msg):
        data = str(msg.payload.decode("utf-8"))
        data = data.split("|")
        "datetime|mic|text"
        if data:
            print(f"{data[0]} {data[1]} >>> {data[2]}")
            print(self.model_recognition(data), "\n")


if __name__ == "__main__":
    Over = Overlord()
