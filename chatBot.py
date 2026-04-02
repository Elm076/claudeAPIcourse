from dotenv import load_dotenv
load_dotenv()

from anthropic import Anthropic

def add_user_message(messages, text):
    user_msg = {"role": "user", "content": text}
    messages.append(user_msg)

def add_assistant_message(messages, text):
    assistant_msg = {"role": "assistant", "content": text}
    messages.append(assistant_msg)

# I'm adding temperature to the prompt. 0.5 to be somewhere in between full crativity (1.0)
# and completly deterministic (0)
def chat(messages, system=None, temperature=0.5):

    params = {
        "model" : model,
        "max_tokens" : 300,
        "messages" : messages,
        "temperature" : temperature
        }
    
    if (system):
        params["system"] = system

    msg = client.messages.create(**params)
    return msg.content[0].text

client = Anthropic()
model = "claude-sonnet-4-0"

messages = []
# Change this to set the temp as you wish
temperature = 0

sys_prompt = input("Input a system prompt to tune this chat bot and make it answer you preffer\n")
while(True):

    text = input("\nType here\n> ")
    endString = "end"

    if (text.casefold() == endString.casefold()):
        break

    add_user_message(messages,text)
    response = chat(messages,sys_prompt,temperature)
    print(response)
    add_assistant_message(messages,response)

print("---- END OF CHAT ----")