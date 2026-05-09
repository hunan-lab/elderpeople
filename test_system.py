import requests
import json
import time
import subprocess
import os

def run_test():
    print("=== 銀髮守護者 Mimo v2.5 系統測試 ===\n")
    
    # 這裡我們不啟動真正的伺服器，直接模擬對類別的調用來展示邏輯
    from database import VectorMemoryEngine
    from iot_manager import IoTCoordinator
    from agents import MimoAgentCluster

    db = VectorMemoryEngine()
    iot = IoTCoordinator()
    agents = MimoAgentCluster(db, iot)
    
    # 預存記憶
    db.save_memory("您在早上 8 點已經吃過藥了。", "Medication")

    test_cases = [
        "今天感覺有點冷",
        "我今天吃過藥了嗎？",
        "孩子們都不回來，我覺得好孤單...",
        "救命！我摔倒了！"
    ]

    for text in test_cases:
        print(f"\n[輸入]: {text}")
        result = agents.process_pipeline(text)
        
        if "thought" in result:
            print(f"[思考鏈]: {result['thought']}")
        print(f"[系統回應]: {result['response']}")
        
        if "iot_status" in result and result["iot_status"]:
            print(f"[設備調度]: {result['iot_status']}")
        
        if "alert_level" in result:
            print(f"[警報級別]: {result['alert_level']}")
        
        time.sleep(1)

if __name__ == "__main__":
    run_test()
