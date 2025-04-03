import openai
import os

# Fetch API key from environment variables
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

### **OpenAI GPT API**
def get_openai_response(prompt_text, model="gpt-3.5-turbo"):
    """
    Sends a prompt string to OpenAI's API and returns the generated response as a string.

    Parameters:
    - prompt_text (str): The user's input text to send to the API.
    - model (str): The language model to use (default is 'gpt-3.5-turbo').

    Returns:
    - str: The response from the OpenAI API, or an error message if something goes wrong.
    """
    try:
        # Create an OpenAI client instance (required in openai>=1.0.0)
        client = openai.OpenAI(api_key=OPENAI_API_KEY)

        # Use the chat completions endpoint to get a response from the model
        response = client.chat.completions.create(
            model=model,  # Specify the model to use
            messages=[     # The conversation history for context (system + user messages)
                {"role": "system", "content": "You are a helpful assistant."},  # System prompt for model behavior
                {"role": "user", "content": prompt_text}                        # User's input message
            ]
        )

        # Return the text content of the first response choice (trimmed of extra whitespace)
        return response.choices[0].message.content.strip()

    except Exception as e:
        return f"An error occurred (OpenAI): {str(e)}"

'''
if __name__ == "__main__":
    # Main block: runs when the script is executed directly

    # Prompt the user for input
    user_input = input("Enter your prompt: ")

    # Call the function with the user's input and get the API's response
    response = get_openai_response(user_input)

    # Print the response returned from the OpenAI API
    print(f"OpenAI Response:\n{response}")
'''