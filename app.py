from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import uvicorn
from database import VectorMemoryEngine
from iot_manager import IoTCoordinator
from agents import MimoAgentCluster

app = FastAPI(title="Elderly Guardian Mimo v2.5 Backend")

# 初始化全局組件
db = VectorMemoryEngine()
iot = IoTCoordinator()
agents = MimoAgentCluster(db, iot)

# 模擬初始數據
db.save_memory("今天早上 9:00 已提醒您服用降血壓藥。", "Medication")

class QueryRequest(BaseModel):
    text: str
    user_id: str = "elderly_01"

@app.post("/ask")
async def process_voice_input(request: QueryRequest):
    try:
        result = agents.process_pipeline(request.text)
        return {
            "status": "success",
            "data": result
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/health_report")
async def get_report():
    # 這裡可以回傳情緒簡報
    return {"report": "長者本週情緒穩定，活動頻率正常。"}

if __name__ == "__main__":
    # 啟動在 8000 端口
    uvicorn.run(app, host="0.0.0.0", port=8000)
