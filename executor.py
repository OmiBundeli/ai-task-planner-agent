from langchain_ollama import OllamaLLM
from langchain_core.prompts import PromptTemplate
import re

class TaskExecutor:
    def __init__(self):
        self.llm = OllamaLLM(model = "llama3.2")

        self.prompt = PromptTemplate(
            input_variables = ["step"],
            template="""
Expand this step into a short, practical action.

Rules:
- Maximum 2 lines
- No headings
- No phrases like "Action Plan" or "Here is"
- Direct instructions only

Step: {step}
"""
        )

    def execute_step(self, step):
        formatted_prompt = self.prompt.format(step=step)
        response = self.llm.invoke(formatted_prompt)

        lines = response.strip().split("\n")

        clean_lines = []
        for line in lines:
            line = line.strip()

            # remove numbering or bullets
            line = re.sub(r"^\d+[\.\)]\s*", "", line)

            # skip empty or junk lines
            if line and not any(phrase in line.lower() for phrase in ["action plan", "here is"]):
                clean_lines.append(line)

        return " ".join(clean_lines[:2])