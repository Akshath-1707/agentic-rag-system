import os
from groq import Groq

# Set GROQ_API_KEY in your environment
client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

# Send a message to the LLM
response = client.chat.completions.create(
    model="llama-3.1-8b-instant",
    messages=[
        {
            "role": "user",
            "content": "What is artificial intelligence? Explain in 3 lines."
        }
    ]
)

# Print the response
print(response.choices[0].message.content)