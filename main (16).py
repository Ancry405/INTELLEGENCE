import json
import asyncio
from typing_extensions import TypedDict
from agents import Agent, Runner, WebSearchTool, function_tool


# TODO: Define a TypedDict called TripInfo with keys:
# - 'destination' (str)
# - 'days' (int)
class TripInfo(TypedDict):
    destination: str
    days: int

# TODO: Modify the function to use the TripInfo TypedDict instead of separate parameters
@function_tool
def estimate_budget(trip_info: TripInfo) -> float:
    """
    Estimate the travel budget for a given destination and number of days.

    Args:
        destination: The travel destination.
        days: Number of days for the trip.

    Returns:
        The estimated budget in USD.
    """
    destination = trip_info["destination"]
    days = trip_info['days']
    # Simple mock logic for demonstration
    base_cost = 150.0
    multiplier = 2.0 if destination.lower() in ["switzerland", "norway"] else 1.0
    return base_cost * days * multiplier
    

# Define the Travel Genie agent with the budget estimation tool
travel_genie = Agent(
    name="Travel Genie",
    instructions=(
        "You are Travel Genie, a friendly and knowledgeable travel assistant. "
        "Recommend destinations, offer travel tips, and estimate budgets using your tools."
    ),
    tools=[
        WebSearchTool(),
        estimate_budget
    ],
    model="gpt-4.1"
)


async def main():
    # Run the agent asking to calculate a budget
    result = await Runner.run(
        starting_agent=travel_genie,
        input="What would be the estimated budget for a 5-day trip to Norway?"
    )
    
    # Display the output
    print("Final Output:\n" + result.final_output + "\n")
    
    # Display the input list to see how it used the tool
    print("Input List:\n" + json.dumps(result.to_input_list(), indent=2))
    
if __name__ == "__main__":
    asyncio.run(main())