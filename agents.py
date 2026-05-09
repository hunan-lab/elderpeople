from typing import Dict, Any, List
import json

class MimoAgentCluster:
    def __init__(self, db, iot):
        self.db = db
        self.iot = iot

    def process_pipeline(self, user_input: str) -> Dict[str, Any]:
        # 0. 緊急機制檢查 (最高優先級)
        emergency_keywords = ["救命", "跌倒", "受傷", "救我"]
        if any(k in user_input for k in emergency_keywords):
            self.db.log_emergency(f"緊急求助: {user_input}")
            return {
                "response": "已偵測到緊急情況！正在聯絡家屬並啟動遠端警報。",
                "action": "EMERGENCY_ALARM",
                "alert_level": "RED"
            }

        # 1. 意圖推理層 (CoT)
        reasoning = self._mimo_cot_reasoning(user_input)
        
        # 2. 本地記憶層 (RAG)
        if "MEM" in reasoning["steps"]:
            mem_context = self.db.search_memory(user_input)
            reasoning["context"] = mem_context

        # 3. 設備調度層 (與 IoT 協作)
        iot_results = []
        for task in reasoning.get("tasks", []):
            res = self.iot.dispatch_with_self_healing(task["action"], task.get("params", {}))
            iot_results.append(res)

        # 4. 情緒監測層
        sentiment = self._analyze_sentiment(user_input)
        
        return {
            "thought": reasoning["thought"],
            "response": self._format_response(reasoning, sentiment),
            "iot_status": iot_results,
            "sentiment": sentiment
        }

    def _mimo_cot_reasoning(self, text: str) -> Dict[str, Any]:
        """模擬 Mimo v2.5 的 CoT 思考鏈"""
        if "冷" in text:
            return {
                "thought": "分析：用戶感到寒冷。環境數據顯示室溫 20度。決策：1. 暖氣 2. 檢查窗戶。",
                "steps": ["ENV_CHECK", "IOT_CONTROL"],
                "tasks": [{"action": "WARM_ROOM"}]
            }
        if "藥" in text:
            return {
                "thought": "分析：詢問醫療記憶。需要檢索時間序列數據。",
                "steps": ["MEM", "LOGIC_CHECK"],
                "tasks": []
            }
        return {"thought": "普通交談", "steps": [], "tasks": []}

    def _analyze_sentiment(self, text: str) -> Dict[str, Any]:
        negative_score = sum(1 for w in ["煩", "累", "沒人"] if w in text)
        return {
            "score": negative_score,
            "label": "Stable" if negative_score == 0 else "Anxious",
            "needs_report": negative_score > 0
        }

    def _format_response(self, reasoning, sentiment):
        if reasoning.get("context"):
            return f"根據我的記錄：{reasoning['context'][0]}。請不用擔心。"
        if sentiment["needs_report"]:
            return "我感覺你今天心情不太好，要聽點輕音樂嗎？我已經告訴孩子們你有空時可以視訊了。"
        return "好的，已經為您安排妥當。"
