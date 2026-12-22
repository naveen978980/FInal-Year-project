# Import PyTorch for model inference
import torch

# Import Hugging Face model and tokenizer classes
from transformers import AutoTokenizer, AutoModelForCausalLM


# Shared client for Hugging Face language model
class LLMClient:

    # Shared model and tokenizer instances
    _model = None
    _tokenizer = None

    # Hugging Face model name
    MODEL_NAME = "Qwen/Qwen3-0.6B"

    def __init__(self):

        # Load the model only if it has not been loaded already
        if LLMClient._model is None:
            self._load_model()

    def _load_model(self):

        print("\n[LLM] Loading Hugging Face model...")

        # Load the tokenizer
        LLMClient._tokenizer = AutoTokenizer.from_pretrained(
            self.MODEL_NAME
        )

        # Load the pretrained language model
        LLMClient._model = AutoModelForCausalLM.from_pretrained(
            self.MODEL_NAME,
            dtype=torch.float32
        )

        # Set model to evaluation mode
        LLMClient._model.eval()

        print("[LLM] Model loaded successfully.")

    def generate(
        self,
        system_prompt: str,
        user_prompt: str,
        max_new_tokens: int = 256
    ) -> str:

        # Prepare system and user messages
        messages = [
            {
                "role": "system",
                "content": system_prompt
            },
            {
                "role": "user",
                "content": user_prompt
            }
        ]

        # Format messages using the model's chat template
        prompt = LLMClient._tokenizer.apply_chat_template(
            messages,
            tokenize=False,
            add_generation_prompt=True,
            enable_thinking=False
        )

        # Convert prompt into model input tensors
        inputs = LLMClient._tokenizer(
            prompt,
            return_tensors="pt"
        )

        print("[LLM] Generating response...")

        # Generate response without calculating gradients
        with torch.inference_mode():

            outputs = LLMClient._model.generate(
                **inputs,
                max_new_tokens=max_new_tokens,
                do_sample=False,
                pad_token_id=LLMClient._tokenizer.eos_token_id
            )

        # Extract only newly generated tokens
        generated_tokens = outputs[
            0
        ][inputs["input_ids"].shape[-1]:]

        # Decode generated tokens into readable text
        response = LLMClient._tokenizer.decode(
            generated_tokens,
            skip_special_tokens=True
        )

        return response.strip()