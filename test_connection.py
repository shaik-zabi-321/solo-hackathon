from groq import Groq
import config


def test_groq_connection():
    try:
        client = Groq(api_key=config.GROQ_API_KEY)
        response = client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=[
                {"role": "user", "content": "hello"}
            ]
        )
        reply = response.choices[0].message.content
        print(reply)
        print("SUCCESS")
    except Exception as e:
        print(f"Error connecting to Groq API: {e}")
        print("Likely causes: invalid API key, lack of internet connection, rate limits, or invalid model name.")
        print("FAILURE")


if __name__ == "__main__":
    test_groq_connection()
