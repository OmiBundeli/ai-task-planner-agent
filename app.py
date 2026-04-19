from planner import TaskPlanner
from executor import TaskExecutor
from validator import StepValidator
from clarifier import Clarifier
import json

def save_to_file(data):
    with open("history.json", "a") as f:
        json.dump(data, f)
        f.write("\n")

def main():
    planner = TaskPlanner()
    executor = TaskExecutor()
    clarifier = Clarifier()
    validator = StepValidator()

    print("=== Task Planner Agent ===")

    goal = input("Enter your goal: ")

    if not goal.strip():
        print("Goal cannot be empty.")
        return
    
    #Clarification
    question = clarifier.clarify(goal)

    if question:
        print("\n Clarification needed: ")
        answer = input(f"{question}: \n")

        goal = goal + " " + answer

    #Planning
    result = planner.generate_plan(goal)

    #Validation
    validate_steps = validator.validate(result["steps"])

    print("\nGenerated Plan:\n")
    
    full_output = {
        "goal" : goal,
        "steps" : []
    }

    for i, step in enumerate(result["steps"], 1):
        print(f"{i}. {step}")

        execution = executor.execute_step(step)

        print(f"   → {execution}\n")

        full_output["steps"].append({
            "step": step,
            "execution": execution
        })

    save_to_file(full_output)

if __name__ == "__main__":
    main()