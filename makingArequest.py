from dotenv import load_dotenv
load_dotenv()

from anthropic import Anthropic

""" In order to make a conversation persistant, we need to keep track of the messages 
in a list and put all togethers when we make the request. We can create helper functions 
to add messages to the list and make it easier to use.
"""
def add_user_message(messages, text):
    user_message = {"role": "user", "content": text}
    messages.append(user_message)

def add_assistant_message(messages, text):
    assistant_message = {"role": "assistant", "content": text}
    messages.append(assistant_message)

def chat(messages):
    message = client.messages.create(
        model=model,
        max_tokens=1000,
        messages=messages,
    )
    return message.content[0].text

client = Anthropic()
model = "claude-sonnet-4-0"

# Start with an empty message list
messages = []
# We add the initial user message and send a request to the API
add_user_message(messages, "Im starting the course Building with the Claude API! Wish me luck")
response = chat(messages)

# Add Claude's response to the conversation history
add_assistant_message(messages, response)

# Add a follow up question and send another request to the API
add_user_message(messages, "What are some tips for getting the most out of the course?")
response = chat(messages)
print(response)

# As you can see if u execute this script, the conversation is persistant and we can have a back and forth with Claude. 
# We can also see that the model is able to remember the context of the conversation and provide relevant responses.

"""
This is a simple example of how to make a request to Claude API using the Anthropic Python SDK.
We need to specify 3 params to create a message:
1. model: The model to use
2. max_tokens: The maximum number of tokens to generate
3. messages: Role of the message (user or assistant) and the content of the message

message = client.messages.create(
    model=model,
    max_tokens=1000,
    messages=[
        {
            "role": "user",
            "content": "Im starting the course Building with the Claude API! Wish me luck"
        }
    ]
)

print(message.content[0].text)

"""
