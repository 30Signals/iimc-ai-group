from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# LangGraph and LangChain imports
from langgraph.prebuilt import create_react_agent
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage

# Import the constructed agent
from travel_agent import travel_agent_executor

app = FastAPI(title="LangGraph Agent API")

# Setup CORS for local testing from index.html
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Define the API endpoint models
from typing import List, Dict, Any

class ChatRequest(BaseModel):
    messages: List[Dict[str, Any]]

@app.post("/chat")
async def chat_endpoint(req: ChatRequest):
    if not travel_agent_executor:
        return {"response": "Error: Agent not initialized properly. Did you set GOOGLE_API_KEY?"}
        
    try:
        # Convert frontend message dicts to LangChain message objects
        langchain_messages = []
        for msg in req.messages:
            role = msg.get("role")
            content = msg.get("content")
            
            if role == "user":
                langchain_messages.append(HumanMessage(content=content))
            elif role == "assistant":
                # For simplicity, we just pass assistant messages as AI messages.
                # In a robust production app, we'd also pass the tool call history.
                from langchain_core.messages import AIMessage
                langchain_messages.append(AIMessage(content=content))
                
        # State expects a dict with the "messages" key.
        inputs = {"messages": langchain_messages}
        
        # Invoke the graph
        result = travel_agent_executor.invoke(inputs)
        
        # Extract the AI's response (last message)
        messages = result.get("messages", [])
        latest_message = messages[-1].content
        
        # Extract tool calls that happened during this run
        tool_calls_made = []
        for msg in messages:
            if hasattr(msg, "tool_calls") and msg.tool_calls:
                for tool_call in msg.tool_calls:
                    tool_calls_made.append({
                        "name": tool_call.get("name"),
                        "args": tool_call.get("args")
                    })
        
        return {
            "response": latest_message,
            "tool_calls": tool_calls_made
        }
    except Exception as e:
        error_msg = str(e)
        if "api_key" in error_msg.lower() or "401" in error_msg or "403" in error_msg:
            return {"response": "Authentication Error: Please set GOOGLE_API_KEY environment variable."}
        return {"response": f"An error occurred: {error_msg}"}

@app.get("/")
def health_check():
    return {"status": "ok", "message": "LangGraph Agent Server running."}

if __name__ == "__main__":
    import uvicorn
    print("Starting LangGraph Agent Server...")
    print("Make sure you have set GOOGLE_API_KEY before sending messages.")
    uvicorn.run("server:app", host="0.0.0.0", port=8000, reload=True)
