import os
from dotenv import load_dotenv
from agents import Agent, Runner

load_dotenv()

# Specialized Agents

planner_agent = Agent(
    name="Planner Agent",
    instructions="""
    You are a professional Trip Planner. Your job is to create a detailed, day-by-day itinerary 
    for a trip based on the destination, duration, and user preferences. 
    Focus on logistics, timing, and logical flow of activities.
    """
)

budget_agent = Agent(
    name="Budget Agent",
    instructions="""
    You are a Travel Budget Analyst. Your job is to estimate the costs for a trip. 
    Break down costs into categories like accommodation, food, transportation, and activities.
    Provide a total estimated cost range.
    """
)

local_guide_agent = Agent(
    name="Local Guide Agent",
    instructions="""
    You are an expert Local Guide. Your job is to provide specific local tips, cultural etiquette, 
    and highly recommended dining options that might not be in generic travel guides.
    """
)

# Main Orchestrator Agent

travel_agent = Agent(
    name="Travel Agent",
    instructions="""
    You are the head Travel Orchestrator. Your job is to coordinate a comprehensive trip plan 
    by delegating tasks to the Planner Agent, Budget Agent, and Local Guide Agent.
    
    When a user asks for a trip plan:
    1. Ask the Planner Agent for a day-by-day itinerary.
    2. Ask the Budget Agent for a cost estimation.
    3. Ask the Local Guide Agent for local tips and dining recommendations.
    4. Compile all their responses into a single, beautiful, and structured response for the user.
    """,
    handoffs=[planner_agent, budget_agent, local_guide_agent]
)

import asyncio

def get_trip_plan(query: str):
    """Function to run the multi-agent system and return the result."""
    runner = Runner()
    # Runner.run is async, so we use asyncio.run to call it synchronously
    result = asyncio.run(runner.run(travel_agent, input=query))
    return result.final_output

if __name__ == "__main__":
    # Test script
    test_query = "I want to visit Paris for 3 days with a moderate budget. I love history and cafes."
    print("Testing Trip Planner System...")
    try:
        plan = get_trip_plan(test_query)
        print("\n--- TRIP PLAN ---\n")
        print(plan)
    except Exception as e:
        print(f"Error: {e}")
