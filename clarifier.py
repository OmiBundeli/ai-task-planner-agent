from langchain_ollama import OllamaLLM
from langchain_core.prompts import PromptTemplate


class Clarifier:
    def __init__(self):
        self.llm = OllamaLLM(model="llama3.2")

        self.prompt = PromptTemplate(
            input_variables=["goal"],
            template="""
Analyze the goal.

Rules:
- If clear → return ONLY: CLEAR
- If vague → return ONLY ONE short question (max 10 words)
- No explanation
- No extra text

Goal: {goal}
"""
        )

    def clarify(self, goal):
        response = self.llm.invoke(self.prompt.format(goal=goal)).strip()

        if "CLEAR" in response.upper():
            return None
        return response