# Import the shared Hugging Face LLM client
from app.llm.llm_client import LLMClient


# Main function to test the language model
def main():

    # Create an LLM client instance
    llm = LLMClient()

    # Define the role and behaviour of the AI
    system_prompt = """
    You are a helpful AI research assistant.
    Provide accurate and concise answers.
    """

    # Define the task given to the AI
    user_prompt = """
    Explain why battery capacity matters
    when comparing smartphones.
    """

    # Generate a response using the Hugging Face model
    response = llm.generate(
        system_prompt=system_prompt,
        user_prompt=user_prompt,
        max_new_tokens=150
    )

    # Display the generated response
    print("\n========== MODEL RESPONSE ==========")
    print(response)


# Execute the main function when this file runs directly
if __name__ == "__main__":
    main()