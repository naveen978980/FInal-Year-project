
# Import the BaseAgent parent class
from app.agents.base_agent import BaseAgent

# Import the shared Hugging Face LLM client
from app.llm.llm_client import LLMClient


# Report Agent generates the final workflow report
class ReportAgent(BaseAgent):

    def __init__(self):

        # Initialise the parent class
        super().__init__("Report Agent")

        # Create the shared LLM client
        self.llm = LLMClient()

    # Execute the report generation task
    def execute(self, input_data: str) -> str:

        print(f"\n[{self.name}] Report generation started...")

        # Define the role and responsibilities
        system_prompt = """
        You are a Report Agent in a multi-agent AI workflow.

        Your responsibilities:

        1. Convert analysis findings into a clear report.
        2. Preserve the original user requirements.
        3. Present the findings in an organised format.
        4. Clearly identify missing information.
        5. Clearly distinguish verified and unverified information.
        6. Do not invent facts or specifications.
        7. Do not claim that research has been verified
           when it has not.

        Generate a professional final report.
        """

        # Provide the analysis results
        user_prompt = f"""
        ANALYSIS RESULTS:

        {input_data}

        REPORT GENERATION TASK:

        Generate a report with the following sections:

        1. Project Overview
        2. Original User Requirements
        3. Research and Analysis Findings
        4. Missing Information
        5. Verification Requirements
        6. Final Summary

        Preserve the information from the analysis.
        Do not introduce unsupported facts.
        """

        # Generate the final report using Qwen3
        report = self.llm.generate(
            system_prompt=system_prompt,
            user_prompt=user_prompt,
            max_new_tokens=500
        )

        print(f"[{self.name}] Report generated.")

        # Return the final report
        return report
