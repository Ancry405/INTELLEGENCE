import json
import asyncio
from agents import Agent, Runner, WebSearchTool

# Define the Travel Genie agent with WebSearchTool
travel_genie = Agent(
    name="Travel Genie",
    instructions=(
        "You are Travel Genie, a friendly and knowledgeable travel assistant. "
        "Recommend exciting destinations and offer helpful travel tips."
    ),
    tools=[WebSearchTool()],
    model="gpt-4.1"
)

# TODO: Write a loop that iterates over travel_genie.tools and prints each tool
for tool in travel_genie.tools:
    print(tool)
 