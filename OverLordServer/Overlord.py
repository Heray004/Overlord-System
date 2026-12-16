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
        self.OverLordServer.will_set("Overlord/alive", "offline", qos=1, retain=True)
        self.OverLordServer.connect(broker, 1883, 60)
        super().__init__(**kwargs, OverLordServer=self.OverLordServer)
        self.last_id = 0
        print("Overlord System готов к работе")
        try:
            self.OverLordServer.loop_forever()
        finally:
            self.OverLordServer.publish("Overlord/alive", "offline", qos=1, retain=True).wait_for_publish()
            self.OverLordServer.disconnect()

    def on_connect(self, client, userdata, flags, rc, properties=None):
        self.OverLordServer.subscribe("Overlord/main")
        self.OverLordServer.publish("Overlord/alive", "online", qos=1, retain=True)

    def on_message(self, client, userdata, msg):
        data = str(msg.payload.decode("utf-8"))
        data = data.split("|")
        if data:
            print(f"{data[0]} {data[1]} >>> {data[2]}")
            print(self.model_recognition(data), "\n")


if __name__ == "__main__":
    Over = Overlord()
