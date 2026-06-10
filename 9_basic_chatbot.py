from langgraph.graph import StateGraph, START, END
from typing import TypedDict, Annotated
from langchain_core.messages import BaseMessage, HumanMessage
from langchain_mistralai import ChatMistralAI
from langgraph.checkpoint.memory import MemorySaver
from dotenv import load_dotenv
from langgraph.graph.message import add_messages
load_dotenv()

class ChatState(TypedDict):

    messages: Annotated[list[BaseMessage], add_messages]

llm=ChatMistralAI()

def chat_node(state: ChatState):

    # take user query from state
    messages = state['messages']

    # send to llm
    response = llm.invoke(messages)

    # response store state
    return {'messages': [response]}

cheakpointer=MemorySaver()
graph = StateGraph(ChatState)

# add nodes
graph.add_node('chat_node', chat_node)

graph.add_edge(START, 'chat_node')
graph.add_edge('chat_node', END)


chatbot = graph.compile(checkpointer=cheakpointer)



thread_id='1'
while True:
    user_message=input("Type hera : ")

    print('user : ' ,user_message)

    if user_message.strip().lower() in ['exit','quit']:
        break
    config={'configuration':{'thread_id':thread_id}}
    finial_state=chatbot.invoke({'messages': [HumanMessage(content=user_message)]},config=config)

    print('AI : ',finial_state['messages'][-1].content)

   