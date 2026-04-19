from langchain_ollama import OllamaLLM
from langchain_core.prompts import PromptTemplate

class StepValidator:
    def __init__(self):
        self.llm = OllamaLLM(model = "llama3.2")
        self.prompt = PromptTemplate(
            input_variables = ["steps"],
            template = """
Review these steps.

Rules:
- Fix order if wrong
- Remove duplicates
- Keep exactly 5 steps
- Keep them high-level
- Output only corrected numbered list

Steps:
{steps}
"""
        )

    def validate(self, steps):
        steps_text = "\n".join([f"{i+1}. {s}" for i, s in enumerate(steps)])

        response = self.llm.invoke(self.prompt.format(steps=steps_text))

        lines = response.strip().split("\n")

        cleaned = []
        for line in lines:
            if line.strip().startswith(tuple(str(i) for i in range(1, 10))):
                cleaned.append(line.split(".", 1)[-1].strip())

        return cleaned[:5]