import os
import argparse
import sys
from dotenv import load_dotenv

from google.genai import types
from google import genai
from call_function import call_function, available_functions
from prompt import system_prompt




load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
if api_key is None:
    raise RuntimeError("API Key missing. Check .env")

client = genai.Client(api_key=api_key)

#prompt the user for a...prompt
#Create the parser object from argparse class
parser = argparse.ArgumentParser(description="Chatbot")

#add an argument
parser.add_argument("user_prompt", type=str, help="User prompt")

#add ability to --verbose
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")

#create variable that passes the argument to the parser
args = parser.parse_args()
#now we can access `args.user_prompt`

#create new list and set user's prompt as the only message (for now)
messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

for x in range(20):
    

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=messages,
        config=types.GenerateContentConfig(system_instruction=system_prompt,
                                            temperature=0,
                                            tools=[available_functions]
                                            ),
        )
    if response.candidates:
        for candidate in response.candidates:
            messages.append(candidate.content)
        
    #print the token metadata
    usage_tokens = response.usage_metadata
    #check that usage_tokens is not None and returns a value before continuing, else raise an exception
    if usage_tokens == None:
        raise RuntimeError("Check connection, no response returned.")

    print(f"User prompt: {args.user_prompt}")
    print(f"Prompt tokens: {usage_tokens.prompt_token_count}")
    print(f"Response tokens: {usage_tokens.candidates_token_count}")

    if response.function_calls:
        list_for_loop = []
        for object in response.function_calls:
        
            function_call_result = call_function(object, args.verbose)
            if not function_call_result.parts:
                raise Exception("Parts empty")
            elif function_call_result.parts[0].function_response == None:
                raise Exception("Error: No function result returned")
            elif function_call_result.parts[0].function_response.response == None:
                raise Exception("No actual function result")
            else:
                list_for_loop.append(function_call_result.parts[0])
                
                if args.verbose:
                    print(f"-> {function_call_result.parts[0].function_response.response}")
        messages.append(types.Content(role="user", parts=list_for_loop))
    
    else:
        #Print the AI's answer to our prompt
        print("Final response: ")
        print(response.text)
        break
        
    
else:
    print("Error: loop limit reached")
    sys.exit(1)



