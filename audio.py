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

# Select model
model = genai.GenerativeModel("models/gemini-2.5-flash")


# Load mp3 file
def load_audio_file(file_path):
    with open(file_path, "rb") as f:
        audio_bytes = f.read()
    return {
        "mime_type": "audio/mp3",
        "data": audio_bytes
    }


# Send audio to Gemini
def chat_with_audio(file_path):
    try:
        audio_part = load_audio_file(file_path)

        response = model.generate_content(
            [
                audio_part,
                "Transcribe this audio and respond properly."
            ]
        )

        return response.text.strip()

    except Exception as e:
        return f"Error: {str(e)}"


# ---- MAIN PROGRAM ----
if __name__ == "__main__":
    print("Audio Chatbot Ready!")
    print("Enter the MP3 file name (inside assets folder). Example: audio.mp3")

    # user enters the file name
    file_name = input("File name: ").strip()

    # create full path
    audio_path = os.path.join("assets", file_name)

    # check if file exists
    if not os.path.exists(audio_path):
        print(f"❌ File not found: {audio_path}")
    else:
        print("Processing audio... Please wait.")
        result = chat_with_audio(audio_path)

        print("\n✅ Gemini Response:")
        print(result)
