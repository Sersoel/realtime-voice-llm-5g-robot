# llm/prompt.py

import argparse
from handlers.openai_handler import get_openai_response

def prompt():
    """
    Parse command-line arguments and send prompt to OpenAI.
    """
    parser = argparse.ArgumentParser(description="OpenAI Prompt Tool")
    parser.add_argument(
        "--prompt",
        type=str,
        required=True,
        help="Prompt text to send to OpenAI"
    )
    args = parser.parse_args()

    # Call the handler and print the response
    result = get_openai_response(args.prompt)
    print(result)

# Entry point
if __name__ == "__main__":
    prompt()