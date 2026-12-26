from agentic_chatbot_backend import chatbot
from langchain_core.messages import BaseMessage, HumanMessage
import streamlit as st # we need this server as localhost to run the chatbot in a web interface

# --- Set a title for the web interface ---
st.title("Agentic Chatbot with LangGraph")

thread_id = '1'
config = {'configurable': {'thread_id': thread_id}}
# response = chatbot.invoke({'messages':[HumanMessage(content="What is Object Oriented Programming?")]}, config=config)
# print(response['messages'][-1].text)

if 'message_history' not in st.session_state:
    st.session_state['message_history'] = [] # this is a dictionary that stored the message to show in the interface

# --- Loading the conversation history ---
for message in st.session_state['message_history']:
    # --- with: Defines the container in which the message content will be displayed.
    # --- st.chat_message(message['role']): This creates a chat message container in the Streamlit interface. The role of the message (either 'user' or 'assistant') determines how the message is displayed (e.g., alignment, styling).
    with st.chat_message(message['role']):
        st.text(message['content'])


# --- We need a box to get the input from the user ---
user_input = st.chat_input('Enter your message:')
# st.write('User input: ' , user_input)
if user_input:
    # --- store the user input in the session state (message_history) ---
    st.session_state['message_history'].append({'role':'user', 'content':user_input})
    # --- every time the user input and the response are stored,
    # --- but the new message would be shown in the chat interface and the previous would not,
    # --- so we need to use "session State" to show the previous messages in the chat interface ---
    with st.chat_message('user'):
        st.text(user_input)
    response = chatbot.invoke({'messages':[HumanMessage(content=user_input)]}, config=config)
    # ai_message = response['messages'][-1].text
    
    
    with st.chat_message('assistant'):
        ai_message = st.write_stream(
        message_chunk.text
        for message_chunk, metadata in chatbot.stream(
        {
            'messages': [HumanMessage(content=user_input)]
        },
        config=config,
        stream_mode='messages'
        )
    )

    # --- store the AI response in the session state (message_history) ---
    st.session_state['message_history'].append({'role':'assistant', 'content':ai_message})
