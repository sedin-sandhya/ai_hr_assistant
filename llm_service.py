import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.getenv("GATELLM_API_KEY"),
    base_url=os.getenv("GATELLM_BASE_URL")
)

model = os.getenv("GATELLM_MODEL")

def generate_overtime_response(employee_name, hours):

    prompt = f"""
        You are an HR Assistant.

        Employee Name: {employee_name}
        Total Overtime Hours: {hours}

        Explain the employee's overtime summary
        in a clear and friendly manner.

        Do not change or recalculate the given total.
    """

    response = client.chat.completions.create(
        model=model,
        messages=[
            {
                "role": "system",
                "content": "You are a helpful HR Assistant."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.3
    )

    return response.choices[0].message.content
