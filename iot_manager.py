import time
import random

class IoTCoordinator:
    def __init__(self):
        # 模擬設備狀態：OK, ERROR
        self.device_status = {
            "curtain": "ERROR", # 故意設定為故障以測試自修復
            "smart_light": "OK",
            "heater": "OK",
            "air_purifier": "OK"
        }

    def dispatch_with_self_healing(self, target_action, params):
        """
        自修復邏輯示例：
        若窗簾 (curtain) 故障無法關閉，則改為調暗燈光 (smart_light)
        """
        print(f"  [IoT] 執行請求: {target_action} | 參數: {params}")
        
        if target_action == "CLOSE_CURTAIN":
            if self.device_status["curtain"] == "ERROR":
                print("  [Healing] 偵測到窗簾故障！啟動替代方案：調暗室內燈光。")
                return self.execute("smart_light", "SET_BRIGHTNESS", {"level": 10})
            else:
                return self.execute("curtain", "CLOSE", {})
        
        elif target_action == "WARM_ROOM":
            return self.execute("heater", "SET_TEMP", {"target": 26})
            
        return {"status": "UNKNOWN_ACTION"}

    def execute(self, device, action, params):
        print(f"  [Hardware] {device} -> {action} ({params}) 執行成功")
        return {"status": "SUCCESS", "device": device, "action": action}
