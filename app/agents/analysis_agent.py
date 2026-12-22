# Import the BaseAgent parent class
from app.agents.base_agent import BaseAgent

# Import the shared Hugging Face LLM client
from app.llm.llm_client import LLMClient


# Analysis Agent analyses the research findings
class AnalysisAgent(BaseAgent):

    def __init__(self):

        # Initialise the parent class
        super().__init__("Analysis Agent")

        # Create the shared LLM client
        self.llm = LLMClient()

    # Execute the analysis task
    def execute(self, input_data: str) -> str:

        print(f"\n[{self.name}] Analysis started...")

        # Define the role and responsibilities
        system_prompt = """
        You are an Analysis Agent in a multi-agent AI workflow.

        Your responsibilities:

        1. Analyse the research findings provided.
        2. Identify the user's original requirements.
        3. Organise relevant information.
        4. Identify missing or unclear information.
        5. Highlight claims that require verification.
        6. Do not invent facts or additional research findings.
        7. Do not treat unverified information as confirmed.

        Return a clear and structured analysis.
        """

        # Provide the research findings to the agent
        user_prompt = f"""
        RESEARCH FINDINGS:

        {input_data}

        ANALYSIS TASK:

        Analyse the findings and organise your response into:

        1. Original requirements
        2. Relevant information found
        3. Information requiring verification
        4. Missing information
        5. Analysis summary

        Do not introduce facts that are not present
        in the research findings.
        """

        # Generate the analysis using Qwen3
        analysis_results = self.llm.generate(
            system_prompt=system_prompt,
            user_prompt=user_prompt,
            max_new_tokens=400
        )

        print(f"[{self.name}] Analysis completed.")

        # Return the analysis to the Workflow Engine
        return analysis_results