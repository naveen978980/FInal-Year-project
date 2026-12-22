from app.agents.research_agent import ResearchAgent
from app.agents.analysis_agent import AnalysisAgent
from app.agents.report_agent import ReportAgent


def main():

    # Create the three agents
    research_agent = ResearchAgent()
    analysis_agent = AnalysisAgent()
    report_agent = ReportAgent()

    # Original user request
    user_prompt = (
        "Find smartphones under 30000 "
        "and compare camera and battery."
    )

    # Step 1: Research
    research_results = research_agent.execute(user_prompt)

    # Step 2: Analysis
    analysis_results = analysis_agent.execute(research_results)

    # Step 3: Report generation
    final_report = report_agent.execute(analysis_results)

    # Display the final report
    print("\n========== FINAL REPORT ==========")
    print(final_report)


if __name__ == "__main__":
    main()