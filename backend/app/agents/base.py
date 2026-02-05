from langchain_openai import ChatOpenAI
from langchain.agents import AgentExecutor, create_openai_functions_agent
from langchain.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain.tools import Tool
import os

class BaseAgent:
    def __init__(self, name: str, model: str = "gpt-4-turbo-preview"):
        self.name = name
        self.model = model
        self.llm = ChatOpenAI(model=model, temperature=0.7, api_key=os.getenv("OPENAI_API_KEY"))
        self.tools = []

    def register_tool(self, tool: Tool):
        self.tools.append(tool)

    def get_executor(self, system_message: str):
        prompt = ChatPromptTemplate.from_messages([
            ("system", system_message),
            ("user", "{input}"),
            MessagesPlaceholder(variable_name="agent_scratchpad"),
        ])
        agent = create_openai_functions_agent(self.llm, self.tools, prompt)
        return AgentExecutor(agent=agent, tools=self.tools, verbose=True)
