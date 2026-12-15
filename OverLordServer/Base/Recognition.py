import pickle
import numpy as np
import json
# from threading import Thread
# -------------------------------------------
# from Base.BaseFunction import BaseFunction
# from Base.DatabaseWR import DatabaseWR
from OverlordControl.MQTT.OverlordControlIR import OverlordControlIR
from OverlordControl.MQTT.OverlordControlZigbee import OverlordControlZigbee
# from OverlordAccess.HomeAssistant.OverlordAccessHA import OverlordAccessHA
# -------------------------------------------


class Recognition(OverlordControlIR, OverlordControlZigbee):  # OverlordAccessHA, DatabaseWR, BaseFunction
    def __init__(self, **kwargs):
        with open(r"Base\Overlord_model_v0.1.pkl", "rb") as model_file:
            self.model_pipeline = pickle.load(model_file)
            print("Модель распознавания Overlord готова к работе")
        super().__init__(**kwargs)

    def call_client(self, method, args):
        req = {"method": method, "args": args}
        self.OverLordServer.publish("Overlord/answer", json.dumps(req), qos=1)
        return f">>> Overlord/answer"

    def model_recognition(self, data):
        words = data[2].split()
        intent = ["another", "{}"]
        if len(words) <= 3:
            probs = self.model_pipeline.predict_proba([data[2]])[0]
            max_prob = np.max(probs)
            if max_prob >= 0.6:
                intent = self.model_pipeline.predict([data[2]])[0]

        if intent[0] == "another":
            return intent[0], eval(intent[1])

        func = getattr(self, intent[0], None)
        if func is not None:
            try:
                s = func(**eval(intent[1]))
                self.OverLordServer.publish("Overlord/result", f"{intent[0]}, {eval(intent[1])}: {s}", qos=1)
                return f"{intent[0]}, {eval(intent[1])}: {s}" # self.executed_voice(voice_id=data[0])
            except AttributeError as E:
                self.OverLordServer.publish("Overlord/result", f"{intent[0]}, {eval(intent[1])}: deny", qos=1)
                return f"{intent[0]}, {eval(intent[1])}: комманда распознанна, но не имеет функции\n, {E}" # , self.deny_voice(voice_id=data[0])
        else:
            s = self.call_client(intent[0], eval(intent[1]))
            return f"{intent[0]}, {eval(intent[1])}: {s}" # self.executed_voice(voice_id=data[0])

