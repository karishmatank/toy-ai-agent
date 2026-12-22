import argparse
import os
import sys
from dotenv import load_dotenv
from openai import OpenAI
from prompts import system_prompt
from call_function import available_functions, call_function
from config import LOOP_ITERATION_LIMIT

def generate_content(client, messages, is_verbose):
    response = client.chat.completions.create(
        model="openrouter/free",
        messages=messages,
        tools=available_functions,
    )

    if not response.usage:
        raise RuntimeError('Failed request, try again.')

    message = response.choices[0].message

    # Model needs to see latest message in next iteration, if needed
    messages.append(message)

    if message.tool_calls:
        for tool_call in message.tool_calls:
            result = call_function(tool_call, verbose=is_verbose)

            if 'content' not in result:
                raise Exception('No content from tool call')

            # Model needs to see results of tool calls
            messages.append(result)

            if is_verbose:
                print(f"-> {result['content']}")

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
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": args.prompt}
    ]

    is_successful = False
    for _ in range(LOOP_ITERATION_LIMIT):
        response = generate_content(client, messages, args.verbose)
        is_still_going = response.choices[0].message.tool_calls
        if not is_still_going:
            is_successful = True
            break

    if not is_successful:
        print("Agent reached the maximum # of iterations")
        sys.exit(1)

    print_output(args.prompt, response, args.verbose)


if __name__ == "__main__":
    main()
