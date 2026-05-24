import os

from groq import Groq


api_key = os.getenv("GROQ_API_KEY")
if not api_key:
    raise ValueError("GROQ_API_KEY environment variable is not set")

client = Groq(api_key=api_key)

response = client.chat.completions.create(
    model="llama-3.3-70b-versatile",  # free model
    messages=[
        {
            "role": "user",
            "content": "Hello! Ek line mein batao aap kaun ho."
        }
    ]
)

# Answer print karo
print("AI ka jawab:")
print(response.choices[0].message.content)