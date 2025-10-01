import asyncio
from agents import Agent, Runner

# Define the travel safety expert agent
safety_expert = Agent(
    name="Travel Safety Expert",
    instructions=(
        "You are trevel safety expert."
        "Provide safety advice and important precauntions for travelers."   
    ),
    model="gpt-4.1"
)

# Define the travel genie agent
# TODO: Update the instructions so Travel Genie answers travel suggestions directly,
# and delegates safety or health questions to the Travel Safety Expert.
travel_genie = Agent(
    name="Travel Genie",
    instructions=(
        "You are Travel Genie, a frienly and khowledge travel assistant."
        "If the user asks for travel recommendations or destinanations, answer directly."
        "If the user asks about travel safety or health,  transfer the request to the Travel Safety Expert."
        ),
    # TODO: Add the handoffs parameter with the Safety Expert agent
    handoffs=[safety_expert],
    model="gpt-4.1"
)

# Example requests to demonstrate delegation
requests = [
    "Suggest in few words a place for a beach vacation?",  # destination
    "Briefly tell me if it's safe to travel to Peru"       # safety
]


async def main():
    # Run each request through the travel genie agent
    for req in requests:
        result = await Runner.run(
            starting_agent=travel_genie,
            input=req
        )
        print("Request:", req)
        print("Handled by:", result.last_agent.name)
        print("Response:\n" + result.final_output + "\n")

if __name__ == "__main__":
    asyncio.run(main())