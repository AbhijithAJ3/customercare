from crewai import Crew
from agents import support_agent,solution_agent,quality_agent
from task import create_support,create_solution,create_quality


print("\n🧠 Customer Support System (type 'exit' to quit)\n")

while True:
    user_input = input("Describe your problem: ").strip()

    if user_input.lower() in ("exit", "quit"):
        print("Exiting...")
        break

    if not user_input:
        print("⚠ Please enter a valid problem.\n")
        continue
    
    support_task=create_support(user_input)
    solution_task=create_solution()
    quality_task=create_quality()

    crew = Crew(
        agents=[support_agent, solution_agent, quality_agent],
        tasks=[support_task,solution_task,quality_task],
        verbose=False
    )

    result = crew.kickoff()

    print("\n📄 FINAL OUTPUT:\n")
    print(result)
    print("\n" + "-" * 50 + "\n")