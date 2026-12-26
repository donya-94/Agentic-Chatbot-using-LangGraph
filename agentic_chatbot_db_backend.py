from langgraph.graph import StateGraph, START, END
from typing import TypedDict, Annotated
from langchain_core.messages import BaseMessage, HumanMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
from langgraph.checkpoint.sqlite import SqliteSaver # we use SQLIite instead of MemorySaver to persist the state graph in a SQLite database
from langgraph.graph.message import add_messages
import sqlite3


load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    temperature=0
    )

class ChatState(TypedDict):
    # --- this is reducers that add messages to the list of messages in the state graph ---
    messages: Annotated[list[BaseMessage], add_messages]



def chat_node(state: ChatState):
    #take user query from state
    messages = state['messages']
    # send to llm
    response = llm.invoke(messages)
    # response store state
    return {'messages': [response]}


# we need to create a connection Obejct to connect to the database
connection_obj = sqlite3.connect(database= 'chatbot.db', check_same_thread= False) # setting a db and multithread saving will be allowed
checkpoint = SqliteSaver(connection_obj)

graph = StateGraph(ChatState)

# add nodes
graph.add_node('chat_node', chat_node)

#add edges
graph.add_edge(START, 'chat_node')
graph.add_edge('chat_node', END)


chatbot = graph.compile(checkpointer=checkpoint)


# --- We want to return the unique Id from database using list ---
def get_all_thread():
    all_threads = set() # define a object of set function that returns just unique values
    for cp in checkpoint.list(None): #None returns everythin, because this functin, list, needs a parameter, thread_id
        # this will show the thread_id inside configurable which is inside config in database
        # print(cp.config['configurable']['thread_id']) # this return repeated thread_id

        all_threads.add(cp.config['configurable']['thread_id']) # this save all threads but just saves unique ones

    return list(all_threads) # returns the result as a list, it is a dictionary itself

# --- Simple Modification instead of codes above ---
# def get_all_threads():
#     # --- Fetch all unique thread IDs from database ---
#     cursor = connection_obj.cursor()
#     cursor.execute('SELECT DISTINCT thread_id FROM chatbot_conversations')
#     threads = cursor.fetchall()
#     return [thread[0] for thread in threads]



# --- Code below is for testing that database is working properly ---
# config = {'configurable': {'thread_id': 'default_thread'}}

# response = chatbot.invoke(
#     {'messages':[HumanMessage(content= 'My name is Dunya')]},
#      config= config 
# )

# print(response)