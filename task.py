from agents import support_agent,solution_agent,quality_agent
from crewai import Task

def create_support(user_input):
    return Task(
         description=f"""
Understand and diagnose the user's problem:

"{user_input}"

Instructions:
- Identify the problem clearly.
- Determine the most likely root cause.
- Use search ONLY if required.
- Do NOT speculate.

Output Format:
Problem:
Cause:
""",
        expected_output="Problem and root cause identified",
        agent=support_agent
    )
def create_solution():
    return Task(
        description="""
Provide a solution based ONLY on the diagnosed problem and cause.

Rules:
- Step-by-step
- Practical
- No theory
- No assumptions

Output Format:
Solution:
1. Step one
2. Step two
3. Step three
""",
        expected_output="Step-by-step solution",
        agent=solution_agent
    )
def create_quality():
    return Task(
       description="""
Review the solution for:
- Correctness
- Clarity
- Logical order

Rules:
- Do NOT add new steps
- Simplify if possible

Output:
Final verified solution.
""",
        expected_output="Final user-ready solution",
        agent=quality_agent
    )
