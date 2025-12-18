"""
LangChain-based Weather Agent with OpenRouter LLM
Uses tool-calling pattern with LangChain agents
"""

import os
from dotenv import load_dotenv
from langchain_community.chat_models import ChatOpenRouter
from langchain.agents import tool
from langchain.agents import AgentExecutor, create_tool_calling_agent
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from tools import get_weather

load_dotenv()

# Initialize OpenRouter LLM
llm = ChatOpenRouter(
    openrouter_api_key=os.getenv("OPENROUTER_API_KEY"),
    model="gpt-3.5-turbo",
    temperature=0.7,
)

# Define weather tool for LangChain
@tool
def weather_tool(city: str) -> str:
    """
    Get weather information for a specific city.
    Use this tool when users ask about weather, temperature, conditions, or forecasts.
    
    Args:
        city: The name of the city to get weather for
        
    Returns:
        Weather information as a formatted string
    """
    return get_weather(city)


def process_query(user_message: str) -> str:
    """
    Process user query using LangChain agent with OpenRouter LLM.
    The agent automatically decides when to use the weather tool.
    """
    try:
        # Define tools
        tools = [weather_tool]
        
        # Create system prompt
        system_prompt = """You are a helpful weather assistant. You have access to a weather tool that can get current weather information for any city in the world.

When a user asks about weather, temperature, conditions, forecasts, or anything related to weather for any city, use the weather_tool to get the information.
Then provide a natural, conversational response to the user with the weather details.

If the user's question is not about weather, politely explain that you only help with weather information."""
        
        # Create prompt template
        prompt = ChatPromptTemplate.from_messages([
            ("system", system_prompt),
            ("user", "{input}"),
            MessagesPlaceholder(variable_name="agent_scratchpad"),
        ])
        
        # Create agent
        agent = create_tool_calling_agent(llm, tools, prompt)
        
        # Create agent executor
        agent_executor = AgentExecutor(
            agent=agent,
            tools=tools,
            verbose=False,
            return_intermediate_steps=False,
            max_iterations=10,
        )
        
        # Run the agent
        result = agent_executor.invoke({"input": user_message})
        
        return result.get("output", "I couldn't process your request. Please try again.")
        
    except Exception as e:
        print(f"Error in agent: {e}")
        import traceback
        traceback.print_exc()
        return f"Error processing query: {str(e)}"
