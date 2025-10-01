rom agents import Agent, WebSearchTool, function_tool, FunctionTool


# Define a function tool for travel budget calculation
@function_tool
def estimate_budget(destination: str, days: int) -> float:
    """
    Estimate the travel budget for a given destination and number of days.

    Args:
        destination: The travel destination.
        days: Number of days for the trip.

    Returns:
        The estimated budget in USD.
    """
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
for tool in travel_genie.tools:
    if isinstance(tool, FunctionTool):
        print(tool.name)
        print(tool.description)
        print(tool.params_json_schema)
# TODO: Iterate over travel_genie.tools
    # TODO: Check if each tool is a FunctionTool
    # TODO: If so, print its name, description and params_json_schema
    
 