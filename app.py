import google.generativeai as genai
import os
from dotenv import load_dotenv

# Load .env file
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("API Key not found! Make sure GEMINI_API_KEY is set in your .env file.")

# Configure Gemini
genai.configure(api_key=API_KEY)

# Print available models
for m in genai.list_models():
    print(m.name)

# Select model
model = genai.GenerativeModel("models/gemini-2.5-flash")

def chat_with_bot(prompt):
    try:
        response = model.generate_content(prompt)
        return response.text.strip()
    except Exception as e:
        return f"Error: {str(e)}"

print("Welcome to Gemini chatbot! Type 'exit' to quit!")

while True:
    user_input = input("You: ")
    
    if user_input.strip().lower() == "exit":
        print("Chatbot: Goodbye!")
        break

    bot_reply = chat_with_bot(user_input)
    print("Chatbot:", bot_reply)
