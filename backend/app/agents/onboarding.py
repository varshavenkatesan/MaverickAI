from app.agents.base import BaseAgent
from langchain.tools import Tool
import json

class OnboardingAgent(BaseAgent):
    def __init__(self):
        super().__init__(name="OnboardingAgent")
        self.register_tools()

    def analyze_curriculum(self, department: str):
        # Mock implementation or real logic
        return f"Curriculum for {department}: Basic generic training."

    def generate_schedule(self, plan_details: str):
        return "Day 1: Setup... Day 30: Project submission."

    def register_tools(self):
        self.register_tool(Tool(
            name="CurriculumAnalyzer",
            func=self.analyze_curriculum,
            description="Analyzes department curriculum requirements"
        ))
        self.register_tool(Tool(
            name="ScheduleGenerator",
            func=self.generate_schedule,
            description="Generates daily schedule"
        ))

    def generate_plan(self, fresher_profile: dict, department: str):
        system_message = f"""
        You are an expert HR Onboarding Specialist.
        Create a comprehensive personalized onboarding plan for a new fresher.
        Department: {department}
        """
        executor = self.get_executor(system_message)
        
        input_data = f"""
        Name: {fresher_profile.get('full_name')}
        Role: {fresher_profile.get('role')}
        Skills: {fresher_profile.get('skills')}
        
        Generate a 30-day onboarding plan JSON.
        """
        
        # In a real scenario, we would parse JSON from the output
        result = executor.invoke({"input": input_data})
        return result['output']
