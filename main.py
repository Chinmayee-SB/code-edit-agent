import os
from dotenv import load_dotenv
from google import genai

load_dotenv()
MODEL ="gemini-3.5-flash"

client = genai.Client(api_key = os.getenv("GEMINI_API_KEY"))
def chat():
    previous_interaction_id: str | None = None
    print("Gemini agent - type 'exit' to quit ")
    while True:
        user_input = input("\nYou: ")
        if user_input.lower() == "exit":
            break
        if not user_input:
            continue
        # Only pass previous_interaction_id when we have one: the SDK types it as
        # `str`, and passing None makes Pylance pick the overload that may return a Stream.
        if previous_interaction_id:
            interaction = client.interactions.create(
                model = MODEL,
                input = user_input,
                previous_interaction_id = previous_interaction_id
            )
        else:
            interaction = client.interactions.create(
                model = MODEL,
                input = user_input
            )
        previous_interaction_id = interaction.id
        print(f"\nGemini: {interaction.output_text}")

if __name__ == "__main__":
    chat()


