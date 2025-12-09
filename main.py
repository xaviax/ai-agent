import os
from dotenv import load_dotenv
from google import genai
import argparse
from google.genai import types
from config import MAX_ITERS
from call_function import available_functions,call_function
from prompts import system_prompt
import sys

def main():
    #take input from user as args
    parser = argparse.ArgumentParser(description="Chatbot")
    #argument one:
    parser.add_argument("prompt", type=str,help="User Prompt")

    #argument two of cli:
    parser.add_argument("--verbose",action="store_true",help="Enable verbose output")
    args = parser.parse_args()

    #set the user's prompt as the only message for now...
    #this stores a list of messages in the conversation
    # and pass in the role appropriately
    messages=[types.Content(role="user",parts=[types.Part(text=args.prompt)])]

    load_dotenv()
    api_key=os.environ.get('GEMINI_API_KEY')

    if not api_key:
        raise RuntimeError('API key not set')

    client = genai.Client(api_key=api_key)

    messages = [types.Content(role="user", parts=[types.Part(text=args.prompt)])]
    if args.verbose:
        print(f"User prompt: {args.prompt}\n")

    iters = 0
    while True:
        iters += 1
        if iters > MAX_ITERS:
            print(f"Maximum iterations ({MAX_ITERS}) reached.")
            sys.exit(1)

        try:
            final_response = generate_content(client, messages, args.verbose)
            if final_response:
                print("Final response:")
                print(final_response)
                break
        except Exception as e:
            print(f"Error in generate_content: {e}")









def generate_content(client, messages, verbose):


        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=messages,
            config=types.GenerateContentConfig(tools=[available_functions],system_instruction=system_prompt),
        )


        if not response.usage_metadata:
            raise RuntimeError("No usage metadata")

        if verbose:
            print("User prompt:", messages[0].parts[0].text)
            print("Prompt tokens:", response.usage_metadata.prompt_token_count)
            print("Response tokens:", response.usage_metadata.candidates_token_count)

        if response.candidates:
            for candidate in response.candidates:
                function_call_content = candidate.content
                messages.append(function_call_content)

        if not response.function_calls and response.text:
            return response.text


        function_responses=[]
        for function_call_part in response.function_calls:
           call_result = call_function(function_call_part, verbose)
           #print(f"Calling function: {function_call_part.name}({function_call_part.args})")

           if not call_result.parts:
               raise RuntimeError("No parts")



           part=call_result.parts[0]
           if not getattr(part, "function_response", None) or part.function_response.response is None:
               raise RuntimeError("Function call missing function_response.response")

           function_responses.append(part)

           if verbose:
               print(f"-> {part.function_response.response}")

        messages.append(
            types.Content(
                role="user",
                parts=function_responses,
            )
        )




if __name__ == "__main__":
    main()
