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

    # Here we make a request but with stream we can extract each word of the response as it generaates
    with client.messages.stream(**params) as stream:
        for text in stream.text_stream:
            print(text, end = "")

    #As we still need the complete message to add to the chat's history
    return stream.get_final_message().content[0].text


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
    add_assistant_message(messages,response)

print("---- END OF CHAT ----")