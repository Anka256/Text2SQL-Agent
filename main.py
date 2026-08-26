import sqlite3
from langgraph.graph import StateGraph, MessagesState, START, END
from langgraph.checkpoint.memory import InMemorySaver
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage
from langchain_core.tools import tool
from langgraph.prebuilt import ToolNode, tools_condition

import os
from dotenv import load_dotenv
load_dotenv()

checkpointer = InMemorySaver()

system_prompt = """
You have to answer the questions properly based on users query or questions.
You can use the sqlite database tool to search queries on our database.

DATABASE SCHEMA

students
- id INTEGER PRIMARY KEY AUTOINCREMENT
- name TEXT
- age INTEGER
- department TEXT
- gpa REAL
- passed INTEGER

courses
- id INTEGER PRIMARY KEY AUTOINCREMENT
- name TEXT
- department TEXT
- credits INTEGER

exams
- id INTEGER PRIMARY KEY AUTOINCREMENT
- student_id INTEGER → students.id
- course_id INTEGER → courses.id
- midterm REAL
- final REAL

enrollments
- id INTEGER PRIMARY KEY AUTOINCREMENT
- student_id INTEGER → students.id
- course_id INTEGER → courses.id
- semester TEXT
"""

@tool
def sql_tool(query: str) -> str:
    """Returns given query on the sqlite database.
    Args:
        query: The sqlite query, should be in docstrings.
    """

    con = sqlite3.connect("my.db")
    cur = con.cursor()
    cur.execute(query)
    rows = cur.fetchall()

    return rows


llm = ChatOpenAI(
    model="openai/gpt-5.6-luna",
    temperature=0.4,
    api_key=os.environ["OPENROUTER_API_KEY"],
    base_url="https://openrouter.ai/api/v1",
    max_retries=3,
)

llm_with_sql_tool = llm.bind_tools([sql_tool])

def agent_node(state: MessagesState):
    history = state["messages"]
    llm_response = llm_with_sql_tool.invoke([SystemMessage(system_prompt)] + history)
    return {"messages": [llm_response]}


graph = StateGraph(MessagesState)

graph.add_node("agent", agent_node)
graph.add_node("tools", ToolNode([sql_tool]))

graph.add_edge(START, "agent")
graph.add_conditional_edges(
    "agent",
    tools_condition
)
graph.add_edge("tools", "agent")
graph.add_edge("agent", END)

app = graph.compile(checkpointer=checkpointer)

config = {"configurable": {"thread_id": "thread-01"}}


while True:
    user_input = input("You: ")
    if user_input.lower() == "q":
        break
    result = app.invoke({"messages": [{"role": "user", "content": user_input}]}, config=config) 
    print("Bot:", result["messages"][-1].content)

