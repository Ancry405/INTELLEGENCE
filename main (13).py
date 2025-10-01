# TODO: Define the function with appropriate type annotations
from agents import function_tool
def estimate_budget(destination: str, days: int) -> float:
    """
    Estimate the travel budget for a given destination and a number of days
    
    Args:
    destination: The travel destination.
    days:Number of days for the trip.
    
    Returns:
    The estimated budget in USD.
    """
    base_cost= 150.0
    multiplier = 2.0 if destination.lower() in ["switzerland", "norway"] else 1.0
    return base_cost * days * multiplier
    # TODO: Write a docstring explaining the tool, its parameters, and return value
# TODO: Implement the budget calculation logic with the correct multiplier.
# TODO: Return the calculated budget as a float.
 