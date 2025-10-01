import asyncio
from agents import Agent, Runner
import json

# Define the agent
agent = Agent(
    name="Travel Genie",
    instructions=(
        "You are Travel Genie, a friendly and knowledgeable travel assistant. "
        "Recommend exciting destinations and offer helpful travel tips."
    ),
    model="gpt-4.1"
)


async def main():
    # Array to manually maintain the conversation history
    conversation_history = []

    # First user message
    user_input_1 = "Can you suggest a unique destination for a food lover?"
    
    # Second user message (follow-up)
    user_input_2 = "What is the best time of year to visit?"
    
    # TODO: Add the first user message to the conversation_history
    conversation_history.append({"role": "user", "content": user_input_1})

    # TODO: Run the agent with the conversation_history
    result = await Runner.run(
        starting_agent=agent,
        input=conversation_history
    )
    
    # TODO: Print the first response
    print(result.final_output)
    

    # TODO: Add the agent's response to the conversation_history
    conversation_history.append({"role": "assistant", "content": result.final_output})

    # TODO: Print the conversation_history
    print(json.dumps(conversation_history, indent=2))

    # TODO: Add the user_input_2 message to the conversation_history
    conversation_history.append({"role": "user", "content": user_input_2})

    # TODO: Run the agent with the updated conversation_history
    result2 = await Runner.run(
        starting_agent=agent,
        input=conversation_history
    )

    # TODO: Print the second response
    print(result2.final_output)
    
if __name__ == "__main__":
    asyncio.run(main())