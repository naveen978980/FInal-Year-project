# Import the Research Agent
from app.agents.research_agent import ResearchAgent


# Test Research Agent execution
def main():

    # Create Research Agent instance
    agent = ResearchAgent()

    # Define a sample user request
    user_prompt = (
        "Find smartphones under 30000 "
        "and compare camera and battery."
    )

    # Execute the Research Agent
    result = agent.execute(user_prompt)

    # Display the research output
    print("\n========== RESEARCH RESULTS ==========")
    print(result)


# Run the test
if __name__ == "__main__":
    main()