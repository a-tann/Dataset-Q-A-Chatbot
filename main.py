"""
Main entry point for the chatbot application
Run this file to start the chatbot
"""

import os
from dotenv import load_dotenv
from src.chatbot import ChatBot

def main():
    load_dotenv()  # Load environment variables from .env file

    CSV_PATH = "data/movies.csv"
    LLM_PROVIDER = os.getenv("LLM_PROVIDER", "openai")

    if not os.path.exists(CSV_PATH):
        print(f"Error: CSV file not found at {CSV_PATH}")
        return
    
    try:
        chatbot = ChatBot(csv_path=CSV_PATH, llm_provider=LLM_PROVIDER)
        chatbot.run_interactive()
    except Exception as e:
        print(f"Error: {e}\n")
        print("\nTroubleshooting tips:")
        print("- Check your .env file is configured correctly")
        print("- Verify your API key is valid")
        print("- Make sure you have internet connection")

if __name__ == "__main__": # only run if you excecute this fule directly
    main()

