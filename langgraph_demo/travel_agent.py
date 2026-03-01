from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.prebuilt import create_react_agent

# Import our custom tools explicitly for demonstration
from tools import wiki_search, get_weather, exchange_rate, country_info, get_coordinates

# Import our custom persona prompt
from prompt import AGENT_SYSTEM_PROMPT

def initialize_travel_agent():
    """
    Initializes a LangGraph ReAct Agent explicitly configured for travel assistance.
    """
    print("Initializing Gemini Model...")
    model = ChatGoogleGenerativeAI(model="gemini-2.0-flash", temperature=0)
    
    # ---------------------------------------------------------
    # TOOL ATTACHMENT 
    # ---------------------------------------------------------
    # Here is where we explicitly define the abilities our agent has.
    # We pass the list of tools to the agent, which allows the Gemini model 
    # to decide when and how to call them based on the user's prompt.
    tools_to_attach = [
        wiki_search,
        get_weather,
        exchange_rate,
        country_info,
        get_coordinates
    ]
    print(f"Attaching {len(tools_to_attach)} real-time tools to the agent...")
    for tool in tools_to_attach:
        print(f" - Attached Tool: {tool.name}")
    # ---------------------------------------------------------

    try:
        # Create a ReAct agent using LangGraph's prebuilt function, 
        # injecting the tools and the specific system prompt instruction.
        agent = create_react_agent(model, tools=tools_to_attach, prompt=AGENT_SYSTEM_PROMPT)
        print("Travel Agent successfully initialized!")
        return agent
        
    except Exception as e:
        print(f"Warning: Failed to initialize Gemini model. Error: {e}")
        return None

# Create a singleton instance for our server to import
travel_agent_executor = initialize_travel_agent()
