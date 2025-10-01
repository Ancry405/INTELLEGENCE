import asyncio
from agents import Agent, Runner

# Define the first agent (Travel Genie)
travel_genie = Agent(
    name="Travel Genie",
    instructions=(
        "You are Travel Genie, a friendly and knowledgeable travel assistant. "
        "Recommend exciting destinations and offer helpful travel tips."
    ),
    model="gpt-4.1"
)

# Define the second agent (Itinerary Writer)
itinerary_writer = Agent(
    name="Itinerary Writer",
    instructions=(
        "You are an expert travel itinerary writer. "
        "Given a destination and user interests, create a concise itinerary."
    ),
    model="o4-mini"
)
packing_list_generator = Agent(
    name="Packing list Generator",
    instructions=(
        "You are a packing list expert. "
        "Given a destination and a travel itinerary, create a detailed packing list for the trip."
    ),
    model="o4-mini"
)

# TODO: Define the third agent (Packing List Generator)
# Note: Use a reasoning model since it receives input from o4-mini

async def main():
    # Step 1: Run the Travel Genie agent
    genie_result = await Runner.run(
        starting_agent=travel_genie,
        input="Suggest a single destination for a honey moon."
    )
    print("Travel Genie response:\n" + genie_result.final_output + "\n")

    # Step 2: Prepare input for the Itinerary Writer
    itinerary_input = genie_result.to_input_list() + [
        {
            "role": "user",
            "content": "Write a 3-day itinerary."
        }
    ]
    itinerary_result = await Runner.run(
        starting_agent=itinerary_writer,
        input=itinerary_input
    )
    print("Itinerary Writer response:\n" + itinerary_result.final_output + "\n")

    # TODO: Get the updated conversation history from itinerary_result using to_input_list()
    # TODO: Add a user message requesting a packing list
    # TODO: Run the Packing List Generator agent with this input
    # TODO: Print the Packing List Generator's response
    conversation_history = itinerary_result.to_input_list()
    packing_input = conversation_history + [
        {
            "role": "user",
            "content": "Now give me a  packing lisl for this trip"
        }
    ]
    packing_result = await Runner.run(
        starting_agent=packing_list_generator,
        input=packing_input
    )
    print("Packing List Generator response:\n" + packing_result.final_output + "\n")
    
    
    
    

if __name__ == "__main__":
    asyncio.run(main())