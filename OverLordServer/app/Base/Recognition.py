import pickle
import numpy as np
# from threading import Thread
# -------------------------------------------
from OverLordServer.app.Base.BaseFunction import BaseFunction
# from Base.DatabaseWR import DatabaseWR
from OverLordServer.app.OverlordControl.MQTT.OverlordControlIR import OverlordControlIR
from OverLordServer.app.OverlordControl.MQTT.OverlordControlZigbee import OverlordControlZigbee
# from OverlordAccess.HomeAssistant.OverlordAccessHA import OverlordAccessHA
# -------------------------------------------


class Recognition(BaseFunction, OverlordControlIR, OverlordControlZigbee):  # OverlordAccessHA, DatabaseWR
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        with open(r"DecisionModel/Overlord_model_v0.1.pkl", "rb") as model_file:
            self.model_pipeline = pickle.load(model_file)
        self.overlord_control_ir_start()
        self.overlord_control_zigbee_start()
        # ha = Thread(target=self.overlord_access_ha_start, daemon=True)
        # ha.start()

    def model_recognition(self, data):
        words = data[2].split()
        intent = ["another", "{}"]
        if len(words) <= 3:
            probs = self.model_pipeline.predict_proba([data[2]])[0]
            max_prob = np.max(probs)
            if max_prob >= 0.6:
                intent = self.model_pipeline.predict([data[2]])[0]

        # self.add_command(sql_id=data[0], command=intent)
        if intent[0] != "another":
            try:
                s = getattr(self, intent[0])(**eval(intent[1]))
                return intent[0], intent[1], # self.executed_voice(voice_id=data[0]), s
            except AttributeError as E:
                return intent[0], intent[1], "комманда распознанна, но не имеет функции\n", E # , self.deny_voice(voice_id=data[0])
        return intent[0], intent[1], # self.deny_voice(voice_id=data[0])
