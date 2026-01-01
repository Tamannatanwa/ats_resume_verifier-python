from dotenv import load_dotenv
import google.generativeai as genai
import os

load_dotenv()

# Configure API key
api_key = os.getenv("GENAI_API_KEY")
print(f"API Key found: {api_key[:10]}..." if api_key else "No API key found!")

genai.configure(api_key=api_key)

print("\n=== Available Models with generateContent support ===\n")

try:
    for m in genai.list_models():
        if 'generateContent' in m.supported_generation_methods:
            print(f"Model Name: {m.name}")
            print(f"Display Name: {m.display_name}")
            print(f"Description: {m.description}")
            print("-" * 50)
except Exception as e:
    print(f"Error listing models: {e}")
    print("\nThis usually means:")
    print("1. Invalid API key")
    print("2. API key doesn't have proper permissions")
    print("3. Network/firewall issues")
    print("\nPlease create a new API key at: https://makersuite.google.com/app/apikey")