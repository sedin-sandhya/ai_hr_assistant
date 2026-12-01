import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.getenv("GATELLM_API_KEY"),
    base_url=os.getenv("GATELLM_BASE_URL")
)

response = client.chat.completions.create(
    model=os.getenv("GATELLM_MODEL"),
    messages=[
        {
            "role": "user",
            "content": "Explain what overtime means in one sentence."
        }
    ]
)

print(response.choices[0].message.content)