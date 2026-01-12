import os
from dotenv import load_dotenv
from src.llm_service import LLMServices

# Load .env file
load_dotenv()

print("="*60)
print("Testing LLM Service (API Key Test)")
print("="*60)

# Show configuration
print(f"\nConfiguration:")
print(f"   Provider: {os.getenv('LLM_PROVIDER', 'openai')}")
print(f"   OpenAI key exists: {os.getenv('OPENAI_API_KEY') is not None}")
print(f"   Anthropic key exists: {os.getenv('ANTHROPIC_API_KEY') is not None}")

# Test 1: Initialize service
print(f"\nTest 1: Initializing LLM...")
try:
    llm = LLMServices(provider=os.getenv("LLM_PROVIDER", "openai"))
    print("LLM initialized successfully!")
except Exception as e:
    print(f"FAILED: {e}")
    print("\nTest suite FAILED - cannot continue")
    exit(1)

# Test 2: Simple question
print(f"\nTest 2: Simple question...")
try:
    response = llm.generate_response("Say 'Hello, I am working!' in one short sentence.")
    
    # Check if response is an error
    if response is None or "Error" in str(response):
        print(f"FAILED: {response}")
        print("\nTest suite FAILED")
        exit(1)
    
    print(f"Response: {response}")
    print("PASSED!")
except Exception as e:
    print(f"FAILED: {e}")
    print("\nTest suite FAILED")
    exit(1)

# Test 3: Question with context
print(f"\nTest 3: Question with movie data...")
context = """title: The Dark Knight
year: 2008
director: Christopher Nolan
rating: 9.0
genre: Action"""

try:
    response = llm.generate_response("Who directed this movie? Answer in one sentence.", context)
    
    # Check if response is an error
    if response is None or "Error" in str(response):
        print(f"FAILED: {response}")
        print("\nTest suite FAILED")
        exit(1)
    
    print(f"Response: {response}")
    print("PASSED!")
except Exception as e:
    print(f"FAILED: {e}")
    print("\nTest suite FAILED")
    exit(1)

# All tests passed
print("\n" + "="*60)
print("ALL TESTS PASSED! API is working perfectly!")
print("="*60)