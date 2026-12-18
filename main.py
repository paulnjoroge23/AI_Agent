import os
import argparse
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

api_key = os.environ.get("OPENROUTER_API_KEY")

if not api_key:
 raise RuntimeError("API key could not be loaded")

client = OpenAI(
        base_url = "https://openrouter.ai/api/v1",
        api_key = api_key,
        )


def create_ai(user_prompt,verbose=False):
 messages =[ 
           {"role":"user", "content":user_prompt}, 
           ]
 
 response = client.chat.completions.create(
       model = "openrouter/free",
       messages = messages
        )
 if verbose:
     usage = response.usage
     prompt_tokens = usage.prompt_tokens
     response_token = usage.completion_tokens
     print(f"User prompt: {user_prompt}")
     print(f"Prompt tokens: {prompt_tokens}")
     print(f"Response tokens:{response_token}")
 print(f"Response: \n{response.choices[0].message.content}")

def main():
    parser = argparse.ArgumentParser(description = "Chatbot")
    parser.add_argument("user_prompt", type=str, help ="Type -p followed by prompt you want to parse ")
    parser.add_argument("--verbose", action = "store_true", help="Enable verbose")
    args = parser.parse_args()
    create_ai(args.user_prompt,args.verbose)

if __name__ == "__main__":
    main()
