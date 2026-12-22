
# Import the three workflow agents
from app.agents.research_agent import ResearchAgent
from app.agents.analysis_agent import AnalysisAgent
from app.agents.report_agent import ReportAgent


# Manages the agents used in the workflow
class AgentManager:

    def __init__(self):

        # Initialise all three agents
        self.agents = {
            "Research Agent": ResearchAgent(),
            "Analysis Agent": AnalysisAgent(),
            "Report Agent": ReportAgent()
        }

        # Define the execution order
        self.execution_order = [
            "Research Agent",
            "Analysis Agent",
            "Report Agent"
        ]

    # Return an agent using its name
    def get_agent(self, agent_name: str):
        return self.agents.get(agent_name)

    # Return the execution sequence
    def get_execution_order(self):
        return self.execution_order
