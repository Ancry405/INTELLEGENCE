from agents import Agent, Runner
from pydantic import BaseModel, Field

# TODO: Create a Pydantic model called TravelBudget with the following string fields:
# - total_cost: The estimated total cost for the trip.
# - accommodation: Details and cost of accommodation.
# - food_estimate: Estimated cost for food during the trip.
# - must_include_activity: A must-do activity to include in the plan.
class TravelBudget(BaseModel):
    total_cost: str = Field(..., description="The estimated total cost for the trip.")
    accommodation: str = Field(..., description="Details and cost of accommodation.")
    food_estimate: str = Field(..., description="Estimated cost for food during the trip.")
    must_include_activity: str = Field(..., description="A must-do activity to include in the plan")
    
# Define the agent
agent = Agent(
    name="Budget Travel Planner",
    instructions=(
        "You are a budget travel planner. Provide a clear breakdown of costs for a trip, "
        "including total cost, accommodation, food estimate, and a must-include activity."
    ),
    model="gpt-4.1",
    # TODO: Set output_type to your TravelBudget model
output_type=TravelBudget
)

# Run the agent synchronously
result = Runner.run_sync(
    starting_agent=agent,
    input="Plan a week in Bali on a mid-range budget.",
)

# TODO: Extract and print each field from the result.final_output individually with clear labels
print(result.final_output)
recommendation = result.final_output
print("Total Cost:", recommendation.total_cost)
print("Accommodation:", recommendation.accommodation)
print("Food Estimate:", recommendation.food_estimate)
print("Must Include Activity:", recommendation.must_include_activity)
