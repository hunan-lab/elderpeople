import time

class XiaomiIoTPlatform:
    """模擬小米 IoT 平台接口"""
    def __init__(self):
        self.devices = {
            "dehumidifier": {"status": "off", "humidity": 75},
            "air_conditioner": {"status": "off", "temp": 26},
            "smart_light": {"status": "on", "brightness": 80}
        }

    def execute(self, command):
        device = command.get("device")
        action = command.get("action")
        params = command.get("params", {})

        if device in self.devices:
            print(f"  [IoT] 正在發送指令至 {device}: {action}({params})")
            time.sleep(0.5) # 模擬網路延遲
            if action == "set_humidity":
                self.devices[device]["humidity"] = params.get("target")
                self.devices[device]["status"] = "on"
            return {"status": "success", "device": device}
        else:
            return {"status": "error", "message": "Device not found"}
