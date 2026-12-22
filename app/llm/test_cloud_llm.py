# Import operating system utilities
import os

# Import Hugging Face inference client
from huggingface_hub import InferenceClient


def main():

    # Read the API token from environment variables
    token = os.getenv("HF_TOKEN")

    # Stop if the API token is missing
    if not token:
        raise ValueError("HF_TOKEN environment variable is missing.")

    # Connect to Hugging Face cloud inference
    client = InferenceClient(
        api_key=token,
        provider="auto"
    )

    # Define the model
    model_name = "meta-llama/Llama-3.1-8B-Instruct"

    # Define system and user messages
    messages = [
        {
            "role": "system",
            "content": "You are a helpful AI research assistant."
        },
        {
            "role": "user",
            "content": "Explain why battery capacity matters in smartphones."
        }
    ]

    print("\n[LLM] Sending request to Hugging Face Cloud...")

    # Request a response from the cloud model
    response = client.chat.completions.create(
        model=model_name,
        messages=messages,
        max_tokens=150
    )

    # Extract the generated response
    result = response.choices[0].message.content

    print("\n========== CLOUD MODEL RESPONSE ==========")
    print(result)


if __name__ == "__main__":
    main()