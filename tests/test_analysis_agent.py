# Import the Research and Analysis Agents
from app.agents.research_agent import ResearchAgent
from app.agents.analysis_agent import AnalysisAgent


def main():

    # Create both agents
    research_agent = ResearchAgent()
    analysis_agent = AnalysisAgent()

    # Original user request
    user_prompt = (
        "Find smartphones under 30000 "
        "and compare camera and battery."
    )

    # Execute the Research Agent
    research_results = research_agent.execute(user_prompt)

    # Pass research findings to the Analysis Agent
    analysis_results = analysis_agent.execute(research_results)

    # Display the analysis
    print("\n========== ANALYSIS RESULTS ==========")
    print(analysis_results)


if __name__ == "__main__":
    main()