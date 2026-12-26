from agentic_chatbot_backend import chatbot 
from langchain_core.messages import BaseMessage, HumanMessage


config = {'configurable': {'thread_id': 'thread-1'}}
# --- the code below generate aresponse at the end of the conversation, but it does not stream the response in real time
# response = chatbot.invoke({'messages': [HumanMessage(content="What is Object Oriented Programming?")]}, config=config)
# print(response['messages'][-1].text)

# --- the code below stream the response in real time
for message_chunks, metadata in chatbot.stream(
    {
        'messages': [HumanMessage(content="What is Object Oriented Programming?")]
    },
    config=config,
    stream_mode='messages'):
    if message_chunks.text:
        print(message_chunks.text, end='', flush=True) # end='' is used to avoid adding a new line after each chunk, and flush=True is used to force the output to be printed immediately

