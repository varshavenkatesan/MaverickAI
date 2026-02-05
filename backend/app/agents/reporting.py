from app.agents.base import BaseAgent

class ReportingAgent(BaseAgent):
    def __init__(self):
        super().__init__(name="ReportingAgent")
        
    def generate_report(self, report_type: str, data: dict):
        # Logic to generate PDF/Excel
        return {"file_url": "http://localhost:8000/reports/123.pdf"}
