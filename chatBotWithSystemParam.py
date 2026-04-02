from dotenv import load_dotenv
load_dotenv()

from anthropic import Anthropic

def add_user_message(messages, text):
    user_msg = {"role": "user", "content": text}
    messages.append(user_msg)

def add_assistant_message(messages, text):
    assistant_msg = {"role": "assistant", "content": text}
    messages.append(assistant_msg)

def chat(messages, system=None):

    params = {
        "model" : model,
        "max_tokens" : 300,
        "messages" : messages
        }
    
    if (system):
        params["system"] = system

    msg = client.messages.create(**params)
    return msg.content[0].text

client = Anthropic()
model = "claude-sonnet-4-0"

messages = []

sys_prompt = input("Input a system prompt to tune this chat bot and make it answer you preffer\n")
while(True):

    text = input("\nType here\n> ")
    endString = "end"

    if (text.casefold() == endString.casefold()):
        break

    add_user_message(messages,text)
    response = chat(messages,sys_prompt)
    print(response)
    add_assistant_message(messages,response)

print("---- END OF CHAT ----")