import os
from langgraph.graph import StateGraph, END
from typing import TypedDict, Annotated, Sequence
import operator
from langchain_core.messages import BaseMessage, HumanMessage, AIMessage
from langchain_openai import ChatOpenAI

class AgentState(TypedDict):
    messages: Annotated[Sequence[BaseMessage], operator.add]
    context: str
    next_step: str

def dummy_retriever_node(state: AgentState):
    # Dummy context retrieval
    return {"context": "GraphRAG is currently mocked. Awaiting Neo4j schema definitions.", "next_step": "generate"}

def generator_node(state: AgentState):
    context = state.get("context", "")
    messages = state["messages"]
    
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key or api_key == "your_openai_api_key_here":
        # Smart Simulation Mode
        last_message = messages[-1].content.lower()
        
        if "weather" in last_message:
            location = "your location"
            words = last_message.split()
            if "in" in words:
                idx = words.index("in")
                if idx + 1 < len(words):
                    location = words[idx + 1].capitalize()
            simulated_response = f"[SIMULATION] The weather in {location} is currently sunny with a high of 28°C and a light breeze."
        elif "time" in last_message:
            from datetime import datetime
            simulated_response = f"[SIMULATION] The current time is {datetime.now().strftime('%H:%M %p')}."
        elif "hello" in last_message or "hi" in last_message:
            simulated_response = "[SIMULATION] Hello! I am AURA-X, your personal AI assistant. How can I help you today?"
        else:
            simulated_response = f"[SIMULATION] I received your message: '{messages[-1].content}'.\n\n(Note: I am running in simulation mode. Please add an OPENAI_API_KEY to the .env file for real AI responses.)"
            
        response = AIMessage(content=simulated_response)
        return {"messages": [response], "next_step": "end"}
        
    try:
        llm = ChatOpenAI(model="gpt-3.5-turbo", temperature=0.7)
        response = llm.invoke(messages)
        return {"messages": [response], "next_step": "end"}
    except Exception as e:
        response = AIMessage(content=f"LLM Error: {str(e)}")
        return {"messages": [response], "next_step": "end"}

workflow = StateGraph(AgentState)
workflow.add_node("retrieve", dummy_retriever_node)
workflow.add_node("generate", generator_node)

workflow.set_entry_point("retrieve")
workflow.add_edge("retrieve", "generate")
workflow.add_edge("generate", END)

app = workflow.compile()

async def run_agent(query: str):
    initial_state = {"messages": [HumanMessage(content=query)], "context": "", "next_step": ""}
    final_state = app.invoke(initial_state)
    return final_state["messages"][-1].content
