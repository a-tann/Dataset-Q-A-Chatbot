""" 
LLM service module
Handles interactions with the language model for generating responses
"""

import os
from openai import OpenAI
from anthropic import Anthropic

class LLMServices:
    """Manages LLM API calls"""

    def __init__(self, provider="openai"):
        self.provider = provider.lower()
    
        if self.provider == "openai":
            self.setup_openai()
        elif self.provider == "anthropic":
            self.setup_anthropic()
        else: 
            raise ValueError(f"Unknown provider: {provider}")
        
    def setup_openai(self):
        api_key = os.getenv("OPENAI_API_KEY")

        if not api_key:
            raise ValueError("OpenAI API key not found in .env file")
        
        self.client = OpenAI(api_key=api_key)
        self.model = "gpt-3.5-turbo"
        print(f"Using OpenAI ({self.model})")

    def setup_anthropic(self):
        api_key = os.getenv("ANTHROPIC_API_KEY")

        if not api_key:
            raise ValueError("Anthropic API key not found in .env file")
        
        self.client = Anthropic(api_key=api_key)
        self.model = "claude-3-haiku-20240307"
        print(f"Using Anthropic Claude ({self.model})")

    def generate_response(self, prompt, context=""):
        try:
            if self.provider == "openai":
                return self.call_openai(prompt, context)
            elif self.provider == "anthropic":
                return self.call_anthropic(prompt, context)
        except Exception as e:
            print(f"Error generating response: {e}")
            return None


    def call_openai(self, prompt, context=""):
        system_prompt = """You are a helpful assistant that answers questions about a movie dataset. Use the data provided to answer accurately and concisely. If the data doesn't contain the answer, say so politely """

        if context:
            full_message = f"""Here is the relevant data:\n{context}\nUser Question: {prompt}"""
        else:
            full_message = prompt

        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": full_message}
            ],
            temperature=0.7,
            max_tokens=500
        )

        return response.choices[0].message.content

    def call_anthropic(self, prompt, context=""):
        system_prompt = """You are a helpful assistant that answers questions about a movie dataset. Use the data provided to answer accurately and consisely, If the data doesn't contian the answer, say so politely"""

        if context:
            full_message = f"""Here is the relevant data:\n{context}\nUser Question: {prompt}"""
        else:
            full_message = prompt

        response = self.client.messages.create(
            model=self.model,
            system=system_prompt,
            messages=[
                {"role": "user", "content": full_message}
            ],
            max_tokens=500
        )

        return response.content[0].text


