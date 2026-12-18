from langgraph.graph import StateGraph, START, END
from typing import TypedDict

class MyState(TypedDict):
    message: str

def say_hello(state: MyState) -> MyState:
    return {"message": "Hello, LangGraph"}

graph = StateGraph(MyState)
graph.add_node("hello", say_hello)
graph.set_edge(START, "hello")
graph.set_edge("hello", END)

app = graph.compile()
result = app.invoke({"message": ""})
print(result)