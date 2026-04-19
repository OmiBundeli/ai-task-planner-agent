import streamlit as st
from planner import TaskPlanner
from executor import TaskExecutor
from clarifier import Clarifier
from validator import StepValidator

planner = TaskPlanner()
executor = TaskExecutor()
clarifier = Clarifier()
validator = StepValidator()

st.title("AI Task Planner Agent")

goal = st.text_input("Enter your goal:")

# store clarification state
if "clarification_needed" not in st.session_state:
    st.session_state.clarification_needed = False
    st.session_state.clarification_question = ""
    st.session_state.final_goal = ""

# Step 1: Check clarification
if st.button("Start Planning"):
    if goal.strip():
        question = clarifier.clarify(goal)

        if question:
            st.session_state.clarification_needed = True
            st.session_state.clarification_question = question
            st.session_state.final_goal = goal
        else:
            st.session_state.final_goal = goal
            st.session_state.clarification_needed = False
    else:
        st.warning("Please enter a goal.")

# Step 2: Ask clarification
if st.session_state.clarification_needed:
    st.subheader("Clarification Needed")
    answer = st.text_input(st.session_state.clarification_question)

    if st.button("Submit Clarification"):
        st.session_state.final_goal += " " + answer
        st.session_state.clarification_needed = False

# Step 3: Generate plan
if st.session_state.final_goal and not st.session_state.clarification_needed:
    result = planner.generate_plan(st.session_state.final_goal)

    validated_steps = validator.validate(result["steps"])

    st.subheader("Plan")

    for i, step in enumerate(validated_steps, 1):
        st.markdown(f"**{i}. {step}**")

        execution = executor.execute_step(step)

        st.write(f"→ {execution}")