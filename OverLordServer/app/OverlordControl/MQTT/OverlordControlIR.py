import paho.mqtt.client as mqtt
from OverLordServer.app.OverlordControl.MQTT.mqtt_data import username, pwd, broker


class OverlordControlIR:
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.__media_topic = "Overlord_Control/volume/set"
        self.__conditioner_mode_topic = "Overlord_Control/conditioner/mode/set"
        self.__conditioner_fan_mode_topic = "Overlord_Control/conditioner/fan_mode/set"
        self.__conditioner_temperature_topic = "Overlord_Control/conditioner/temperature/set"
        self.__client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
        self.__client.username_pw_set(username, pwd)

    def overlord_control_ir_start(self, **kwargs):
        print("Overlord Control IR готов к работе")

    def conditioner_mod(self, mod=None, **kwargs):
        self.__client.connect(broker, 1883, 60)
        self.__client.publish(self.__conditioner_mode_topic, mod)
        self.__client.disconnect()
        return self.__conditioner_mode_topic, "<<<", mod

    def vol_set(self, vol=None, **kwargs):
        self.__client.connect(broker, 1883, 60)
        self.__client.publish(self.__media_topic, vol)
        self.__client.disconnect()
        return self.__media_topic, "<<<", vol
