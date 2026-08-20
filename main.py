from langgraph.graph import StateGraph, MessagesState, START, END
from langgraph.checkpoint.memory import InMemorySaver
from langchain_openai import ChatOpenAI

import os
from dotenv import load_dotenv
load_dotenv()

checkpointer = InMemorySaver()

llm = ChatOpenAI(
    model="openai/gpt-5.6-luna",
    temperature=0.4,
    api_key=os.environ["OPENROUTER_API_KEY"],
    base_url="https://openrouter.ai/api/v1",
)

def agent_node(state: MessagesState):
    messages = state["messages"]
    llm_response = llm.invoke(messages)
    return {"messages": [llm_response]}



graph = StateGraph(MessagesState)

graph.add_node("agent", agent_node)

graph.add_edge(START, "agent")
graph.add_edge("agent", END)

app = graph.compile(checkpointer=checkpointer)

config = {"configurable": {"thread_id": "thread-01"}}


while True:
    user_input = input("You: ")
    if user_input.lower() == "q":
        break
    result = app.invoke({"messages": [{"role": "user", "content": user_input}]}, config=config) 
    print("Bot:", result["messages"][-1].content)

