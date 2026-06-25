from google import genai

# Paste your Gemini API key here
API_KEY = "YOUR_API_KEY_HERE"

# Create Gemini client
client = genai.Client(api_key=API_KEY)


def ask_ai(question):
    """
    Send a question to Gemini and return the answer.
    """

    try:
        response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=f"""
You are an AI Linux Assistant.

Answer briefly.
Maximum 5 lines.
Give Linux commands when useful.

Question:
{question}
"""
)

        return response.text

    except Exception as e:
        return f"AI Error: {str(e)}"


# Test file directly
if __name__ == "__main__":

    question = input("Ask AI: ")

    answer = ask_ai(question)

    print("\nAI Response:\n")
    print(answer)
