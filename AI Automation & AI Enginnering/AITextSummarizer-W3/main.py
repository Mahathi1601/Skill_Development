from google import genai
from dotenv import load_dotenv
import os
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)
def summarize(text, choice):
    if choice == "1":
        instruction = "Summarize in 50 words."
    elif choice == "2":
        instruction = "Summarize in 150 words."
    elif choice == "3":
        instruction = "Give exactly 5 bullet points."
    else:
        print("Invalid choice!")
        return
    
    prompt = f"""
    You are an expert summarizer.
    {instruction}
    Use simple English. Don't add extra information.

    Text: {text}
    """

    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt
        )
        print("\nSummary:\n", response.text)
    except Exception as e:
        print("API Error:", e)

def main():
    if not api_key:
        print("API key missing!")
        return
    text = input("Enter text: ")
    if not text.strip():
        print("Please enter some text!")
        return
    print("\n1. Short Summary")
    print("2. Detailed Summary")
    print("3. Bullet Points")
    choice = input("Choose (1/2/3): ")
    summarize(text, choice)

if __name__ == "__main__":
    main()
