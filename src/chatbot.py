"""
Chatbot Module
Connects data handling and LLM service to answer questions
"""

from src.data_handler import DataHandler
from src.llm_service import LLMServices

class ChatBot:

    def __init__(self, csv_path, llm_provider="openai"):
        print("Initializing chatbot...")

        self.data_handler = DataHandler(csv_path) # create DataHandler object, loads CSV data
        self.llm_service = LLMServices(provider=llm_provider) # create LLMServices object, connects to API

        print("Chatbot is ready!")

    def ask(self, question):
        print(f"\nProcessing: '{question}'")

        context = self.data_handler.dataframe.to_string(index=False) # get all the movie data as context (convert all dataframe to string)
        response = self.llm_service.generate_response(question, context) # send question + data to LLM

        return response
    
    def run_interactive(self):
        print("\n" + "="*60)
        print("Welcome to the Movie Dataset Chatbot!")
        print("="*60)
        print("\nAsk me anything about the movies!")
        print("Type 'quit' or 'exit' to stop.\n")

        while True:
            try:
                user_input = input("You: ").strip() # get user input

                if user_input.lower() in ['quit', 'exit']:
                    print("\nThanks for chatting! Goodbye!")
                    break

                if not user_input: # empty input, skip and ask again
                    continue

                response = self.ask(user_input) # get response from LLM
                print(f"\nChatBot: {response}\n")

            except KeyboardInterrupt: # catches CTRL + C to exit gracefully
                print("\n\nInterrupted. Exiting...")
                break      
            except Exception as e:
                print(f"Error: {e}\n")

            
    

