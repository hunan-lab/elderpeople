import sys
import time
import io
from rich.console import Console
from rich.panel import Panel
from rich.layout import Layout
from rich.live import Live
from rich.table import Table
from rich import print as rprint

# Force UTF-8 encoding for Windows terminal
sys.stdout = io.TextIOWrapper(sys.stdout.detach(), encoding='utf-8', errors='replace')
sys.stderr = io.TextIOWrapper(sys.stderr.detach(), encoding='utf-8', errors='replace')

from memory_db import MemoryManager
from agents import (
    IntentionReasoningAgent, 
    RAGMemoryAgent, 
    DeviceExecutorAgent, 
    SupervisorAgent
)
from mock_iot import XiaomiIoTPlatform

class ElderGuardianSystem:
    def __init__(self):
        self.console = Console()
        self.memory = MemoryManager()
        self.iot = XiaomiIoTPlatform()
        
        # Initialize Agents
        self.intention_agent = IntentionReasoningAgent("Intention", self.memory)
        self.memory_agent = RAGMemoryAgent("RAG", self.memory)
        self.executor_agent = DeviceExecutorAgent("Executor", self.memory)
        self.supervisor_agent = SupervisorAgent("Supervisor", self.memory)
        
        self.memory.init_demo_data()

    def process_input(self, user_input):
        self.console.print(f"\n[bold cyan]👤 長者：[/bold cyan] {user_input}")
        
        # 1. 感知意圖層 (CoT)
        with self.console.status("[bold yellow]思考中 (Intention Agent)...[/bold yellow]"):
            reasoning = self.intention_agent.reason(user_input)
            time.sleep(0.8)
        
        rprint(Panel(f"[italic white]{reasoning['thought']}[/italic white]", title="[bold blue]🧠 CoT 推理過程[/bold blue]"))

        # 2. 本地記憶層 (RAG)
        context = ""
        if reasoning['intent'] == "MEMORY_RETRIEVAL":
            with self.console.status("[bold green]檢索本地知識庫 (RAG Agent)...[/bold green]"):
                context = self.memory_agent.fetch_context(reasoning)
                rprint(Panel(context, title="[bold green]📚 記憶檢索結果[/bold green]"))

        # 3. IoT 指令調度層
        commands = self.executor_agent.generate_commands(reasoning)
        if commands:
            with self.console.status("[bold magenta]執行硬體動作 (Executor Agent)...[/bold magenta]"):
                for cmd in commands:
                    self.iot.execute(cmd)
                rprint(f"[bold green]✅ 已執行：[/bold green] 調整除濕機至 50%")

        # 4. 情緒健康監測
        analysis = self.supervisor_agent.analyze_wellbeing(user_input, [])
        self.memory.log_conversation("User", user_input, analysis['sentiment'])
        
        # 顯示監控簡報
        self.display_report(analysis)

    def display_report(self, analysis):
        table = Table(title="🛡️ 情緒健康即時監測", show_header=True, header_style="bold magenta")
        table.add_column("監測項目", style="dim")
        table.add_column("狀態/結果")
        
        color = "green" if analysis['alert_level'] == "Green" else "yellow"
        table.add_row("情緒建模", f"[{color}]{analysis['sentiment']}[/{color}]")
        table.add_row("認知一致性", analysis['cognitive_check'])
        table.add_row("預警等級", f"[{color}]{analysis['alert_level']}[/{color}]")
        
        self.console.print(table)
        if analysis['alert_level'] != "Green":
            rprint(f"[bold red]⚠️  預警：偵測到情緒波動，已生成簡報發送至家屬 App。[/bold red]")

    def run(self):
        self.console.print(Panel.fit(
            "   👴 [bold white]銀髮守護者：MiLM 智慧照護系統[/bold white] 👵   \n   [dim]Intention-Driven & Emotional Care Agent[/dim]",
            style="bold on blue"
        ))
        
        demo_inputs = [
            "房間感覺黏黏的，不舒服。",
            "我今天有吃血壓藥嗎？我不記得了。",
            "孩子們都好忙，都沒人理我，真沒意思..."
        ]
        
        for text in demo_inputs:
            self.process_input(text)
            self.console.print("\n" + "="*50 + "\n")
            time.sleep(1)

if __name__ == "__main__":
    system = ElderGuardianSystem()
    system.run()
