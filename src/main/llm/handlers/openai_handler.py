import openai
import os

# Load API key from environment variable
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
# if not OPENAI_API_KEY:
#     raise EnvironmentError(
#         "OPENAI_API_KEY environment variable not set.\n\n"
#         "To fix this, run:\n"
#         "  export OPENAI_API_KEY=your-api-key-here\n"
#     )

def get_openai_response(prompt: str) -> str:
    """
    Send a prompt to OpenAI ChatCompletion API and return the response.

    Args:
        prompt (str): User input to send to the LLM.

    Returns:
        str: The content of the response message.
    """
    client = openai.OpenAI(api_key=OPENAI_API_KEY)
    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": prompt}
        ]
        )
    return response.choices[0].message.content.strip()