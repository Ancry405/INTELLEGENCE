from agents import Agent, Runner

agent = Agent(
    name="Joke G",
    instructions="Always tell a short, lighthearted joke when asked."
)

result = Runner.run_sync(
    starting_agent=agent,
    input="Tell me please your favourite joke"
)

print(result.final_output)
