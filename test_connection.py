
from groq import Groq
from config import GROQ_API_KEY, MODEL_NAME, validate_config

# Validate configuration
validate_config()

# Initialize Groq client
client = Groq(api_key=GROQ_API_KEY)

print("Connecting to Groq...")

# Send a test request
response = client.chat.completions.create(
    model=MODEL_NAME,
    messages=[
        {
            "role": "user",
            "content": "Explain an enterprise AI knowledge assistant in two sentences."
        }
    ],
    max_tokens=150,
    temperature=0.2
)

print("\nGroq API Connection Successful!")
print("Model:", MODEL_NAME)
print("\nResponse:")
print(response.choices[0].message.content)

