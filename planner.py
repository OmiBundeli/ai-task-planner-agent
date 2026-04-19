from langchain_ollama import OllamaLLM
from langchain_core.prompts import PromptTemplate
import re

class TaskPlanner:
    def __init__(self):
        self.llm = OllamaLLM(model="llama3.2")

        self.prompt = PromptTemplate(
            input_variables=["goal"],
            template="""
You are a task planning assistant.

Break the goal into exactly 5 HIGH-LEVEL steps.

Rules:
- Steps must be general (not detailed actions)
- Do NOT include specific exercises, numbers, or instructions
- Each step should represent a phase of the process
- Each step must be under 6 words
- No explanation
- Output only a numbered list

Goal: {goal}
"""
        )

    def generate_plan(self, goal):
        formatted_prompt = self.prompt.format(goal=goal)
        response = self.llm.invoke(formatted_prompt)

        lines = response.strip().split("\n")

        steps = []
        for line in lines:
            match = re.match(r"^\s*\d+[\.\)]?\s*(.*)", line)
            if match:
                step_text = match.group(1).strip()
                steps.append(step_text)

        return {
            "goal": goal,
            "steps": steps[:5]
        }
        

if __name__ == "__main__":
    planner = TaskPlanner()

    goal = "Start a fitness YouTube channel"

    plan = planner.generate_plan(goal)

    print(plan)