from app.agents.base import BaseAgent

class AssessmentAgent(BaseAgent):
    def __init__(self):
        super().__init__(name="AssessmentAgent", model="gpt-4")
    
    def evaluate_quiz(self, quiz_data: dict, answers: dict):
        system_message = "You are an expert generic tutor and evaluator. Grade the quiz and provide feedback."
        executor = self.get_executor(system_message)
        
        input_data = f"""
        Quiz Questions: {quiz_data}
        Student Answers: {answers}
        
        Provide JSON output with 'score', 'feedback', and 'corrections'.
        """
        result = executor.invoke({"input": input_data})
        return result['output']
