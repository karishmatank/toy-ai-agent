import argparse
import os
from dotenv import load_dotenv
from openai import OpenAI

def generate_content(client, messages):
    response = client.chat.completions.create(
        model="openrouter/free",
        messages=messages,
    )

    if not response.usage:
        raise RuntimeError('Failed request, try again.')

    return response

def print_output(prompt, response, is_verbose):
    if is_verbose:
        print(f"User prompt: {prompt}")
        print(f"Model: {response.model}")
        print(f"Prompt tokens: {response.usage.prompt_tokens}")
        print(f"Response tokens: {response.usage.completion_tokens}")

    print(f"Response:\n{response.choices[0].message.content}")

def main():
    load_dotenv()

    # CLI parser
    parser = argparse.ArgumentParser(description="Toy LLM Chatbot")
    parser.add_argument('prompt', type=str, help="Enter a prompt to ask an LLM")
    parser.add_argument('--verbose', action='store_true', help="Enable verbose output")
    args = parser.parse_args()

    # Load OpenRouter API key
    api_key = os.environ.get('OPENROUTER_API_KEY')
    if not api_key:
        raise RuntimeError('OpenRouter API key is not set in environment.')

    # Use OpenAI SDK to access OpenRouter
    client = OpenAI(
        base_url='https://openrouter.ai/api/v1',
        api_key=api_key
    )

    messages = [
        {"role": "user", "content": args.prompt}
    ]

    response = generate_content(client, messages)
    print_output(args.prompt, response, args.verbose)


if __name__ == "__main__":
    main()
