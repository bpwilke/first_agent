import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
import argparse
from prompts import system_prompt
from functions.get_files_info import schema_get_files_info, get_files_info
from functions.get_file_content import schema_get_file_content, get_file_content
from functions.run_python_file import schema_run_python_file, run_python_file
from functions.write_file import schema_write_file, write_file

available_functions = types.Tool(
    function_declarations=[schema_get_files_info, schema_get_file_content, schema_run_python_file, schema_write_file]
)

def call_function(function_call, verbose=False):
    function_map = {
        "get_file_content": get_file_content,
        "get_files_info": get_files_info,
        "run_python_file": run_python_file,
        "write_file": write_file,
    }

    if verbose:
        print(f"Calling function: {function_call.name}({function_call.args})")
    else:
        print(f" - Calling function: {function_call.name}")

    function_name = function_call.name or ""

    if function_name not in function_map:
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_name,
                    response={"error": f"Unknown function: {function_name}"},
                )
            ],
        )
    else:
        args = dict(function_call.args) if function_call.args else {}
        args['working_directory'] = "./calculator"
        function_result = function_map[function_name](**args)
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_name,
                    response={"result": function_result},
                )
            ],
        )


def main():
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")

    args = parser.parse_args()

    load_dotenv()

    try:
        api_key = os.environ.get("GEMINI_API_KEY")
    except:
        raise RuntimeError('the Gemini API key cannot be found')

    client = genai.Client(api_key=api_key)

    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

    for _ in range(20):
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=messages,
            config=types.GenerateContentConfig(
                tools=[available_functions],
                system_instruction=system_prompt,
                temperature=0
            )
        )

        if response.usage_metadata is None:
            raise RuntimeError("Gemini API Response Failed")

        if args.verbose:
            print(f'User prompt: {args.user_prompt}')
            print(f'Prompt tokens: {response.usage_metadata.prompt_token_count}')
            print(f'Response tokens: {response.usage_metadata.candidates_token_count}')

        # Add model's response candidates to conversation history
        if response.candidates:
            for candidate in response.candidates:
                messages.append(candidate.content)

        # If no function calls, we have a final response
        if not response.function_calls:
            print("Final response:")
            print(response.text)
            return

        # Process function calls and collect results
        function_responses = []
        for function_call in response.function_calls:
            function_call_result = call_function(function_call, verbose=args.verbose)

            if not function_call_result.parts:
                raise Exception(f"Function call result for '{function_call.name}' returned no parts")

            if function_call_result.parts[0].function_response is None:
                raise Exception(f"Function call result for '{function_call.name}' has no function_response")

            if function_call_result.parts[0].function_response.response is None:
                raise Exception(f"Function call result for '{function_call.name}' has no response value")

            function_responses.append(function_call_result.parts[0])

            if args.verbose:
                print(f"-> {function_call_result.parts[0].function_response.response}")

        # Append all function results back into the conversation
        messages.append(types.Content(role="user", parts=function_responses))

    print("Error: maximum iterations reached without a final response")
    exit(1)


if __name__ == "__main__":
    main()