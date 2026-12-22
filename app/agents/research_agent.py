# Import the BaseAgent parent class
from app.agents.base_agent import BaseAgent

# Import the shared Hugging Face LLM client
from app.llm.llm_client import LLMClient


# Research Agent handles the initial research task
class ResearchAgent(BaseAgent):

    def __init__(self):

        # Initialise the parent class with the agent name
        super().__init__("Research Agent")

        # Create the shared LLM client
        # The previously loaded Qwen model will be reused
        self.llm = LLMClient()

    # Execute the research task
    def execute(self, input_data: str) -> str:

        # Display the agent execution status
        print(f"\n[{self.name}] Research started...")

        # Define the role and responsibilities of the Research Agent
        system_prompt = """
        You are a Research Agent in a multi-agent AI workflow.

        Your responsibilities:

        1. Understand the original user request.
        2. Identify the important requirements.
        3. Follow the user's constraints carefully.
        4. Organise findings into clear sections.
        5. Do not intentionally ignore any user requirement.
        6. Do not invent facts or claim that information
           has been verified when it has not.
        7. Clearly mention uncertainty.

        You do not have access to live internet search.
        Treat your response as preliminary research,
        not verified real-time information.

        Return clear and structured research findings.
        """

        # Prepare the user prompt using the original input
        user_prompt = f"""
        ORIGINAL USER REQUEST:

        {input_data}

        RESEARCH TASK:

        Analyse the request and provide relevant preliminary
        research findings.

        Organise your response using:

        1. User requirements
        2. Important factors
        3. Relevant findings
        4. Limitations and uncertainties
        """

        # Send the system prompt and user prompt to Qwen3
        research_results = self.llm.generate(
            system_prompt=system_prompt,
            user_prompt=user_prompt,
            max_new_tokens=400
        )

        # Display research completion status
        print(f"[{self.name}] Research completed.")

        # Return research findings to the Workflow Engine
        return research_results