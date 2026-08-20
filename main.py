from langgraph.graph import StateGraph, MessagesState, START, END
from langchain_openai import ChatOpenAI

import os
from dotenv import load_dotenv
load_dotenv()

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

app = graph.compile()

user_input = input("Say something: ")
result = app.invoke({"messages": [{"role": "user", "content": user_input}]})
print(result["messages"][-1].content)