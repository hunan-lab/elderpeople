# 銀髮守護者 (Elderly Guardian) 🧓✨
### 基於 Mimo v2.5 與 Multi-Agent 協作的長者智慧家居語音 Agent 與情緒照護系統

> **⚠️ 聲明：本專案目前為「測試版本 (Beta Version)」，僅供開發測試與概念驗證使用。**

## 📖 專案簡介
「銀髮守護者」旨在解決現有智慧家居對長者交互門檻高、缺乏長期記憶與主動情感關懷的痛點。透過 **Mimo v2.5** 大模型作為中央大腦，結合多智能體 (Multi-Agent) 協作架構，系統能理解長者的模糊語意（如「房間黏黏的」），提供具備時序性的用藥記憶檢索，並主動監測長者的情緒健康。

## 🚀 核心功能
*   **🧠 意圖推理層 (Intention Reasoning Agent)**：採用 CoT (Chain of Thought) 技術，將模糊感官描述精準轉化為硬體執行動作。
*   **📚 本地記憶層 (RAG Memory Agent)**：整合 SQLite 與向量檢索技術，數位化長者生活細節，消除 AI 幻覺，精確回答如「我吃過藥了嗎？」等問題。
*   **🔌 設備調度與自修復 (Device Executor Agent)**：對接 IoT 平台，具備故障自修復邏輯（例如：窗簾故障時自動調整燈光）。
*   **🛡️ 情緒健康監測 (Supervisor Agent)**：背景分析語氣、詞彙與認知完整性，發現異常即刻生成情緒簡報並推送至家屬端。
*   **🚨 緊急求助機制**：偵測「救命」、「跌倒」等高風險詞彙，立即觸發最高優先級預警。

## 🛠️ 技術棧
*   **核心模型**：Mimo v2.5 (支援 CoT 推理)
*   **後端框架**：FastAPI
*   **資料庫**：SQLite + Vector Search (模擬 FAISS 檢索)
*   **硬體通訊**：MQTT / 小米 IoT 模擬接口
*   **UI 呈現**：Rich 終端儀表板

## 📁 專案結構
```text
├── backend/
│   ├── app.py             # FastAPI 伺服器主入口
│   ├── agents.py          # Multi-Agent 協作集群邏輯
│   ├── database.py        # 向量記憶引擎與數據管理
│   ├── iot_manager.py     # 設備控制與自修復邏輯
├── main.py                # 終端展示版主程式
├── test_system.py         # 核心功能集成測試腳本
└── requirements.txt       # 依賴套件清單
```

## ⚙️ 快速開始

### 1. 安裝環境
請確保您的系統已安裝 Python 3.9+。
```bash
pip install -r requirements.txt
```

### 2. 運行演示
執行以下腳本以查看系統在不同場景下的推理與執行過程：
```bash
python test_system.py
```

### 3. 啟動 API 服務
```bash
uvicorn backend.app:app --reload
```

## 📊 預期 Token 消耗
本系統設計為 24 小時持續監測與高頻 Agent 推理，預計每日消耗約 **500 萬至 1100 萬 Tokens**，以維持精確的環境感知與情緒建模。

## 📝 開發中特性
- [ ] 接入 Faster-Whisper 語音識別。
- [ ] 整合 MQTT 實際控制 ESP32 硬體設備。
- [ ] 增加家屬端 Web 儀表板。

---
**本專案由 [您的名字/團隊名] 開發。歡迎提交 Issue 或 Pull Request 來改進測試版本！**
