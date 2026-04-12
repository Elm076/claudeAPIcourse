from dotenv import load_dotenv
load_dotenv()

from anthropic import Anthropic
import json

def add_user_message(messages, text):
    user_msg = {"role": "user", "content": text}
    messages.append(user_msg)

def add_assistant_message(messages, text):
    assistant_msg = {"role": "assistant", "content": text}
    messages.append(assistant_msg)

# I'm adding a stop string to end the prompt generation when json,code... ended generating
def chat(messages, stop_sequences = None):

    params = {
        "model" : model,
        "max_tokens" : 300,
        "messages" : messages,
        }
    
    if (stop_sequences):
        params["stop_sequences"] = stop_sequences

    response = client.messages.create(**params)

    return response.content[0].text


client = Anthropic()
model = "claude-sonnet-4-0"

messages = []
jsonBegin = "```json"
# Remember Claude's API only accepts lists as stop_sequences input. If we try to give a str it will fail
jsonEnd = ["```"]

add_user_message(messages, "Generate a very short event bridge rule as json with a explanation")
add_assistant_message(messages,jsonBegin)
jsonUnformated = chat(messages,jsonEnd)

print(jsonUnformated)
print("\nNow im printing the JSON object:\n")
jsonFormated = json.loads(jsonUnformated.strip())
print(jsonFormated)

