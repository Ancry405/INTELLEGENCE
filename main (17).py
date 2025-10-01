 from agents import Agent, WebSearchTool

# Define the Researcher agent with WebSearchTool
researcher = Agent(
    name="Travel Researcher",
    instructions=(
        "You are a travel researcher. "
        "Search for the latest travel news and summarize your findings."
    ),
    tools=[WebSearchTool()],
    model="gpt-4.1"
)

# TODO: Convert the researcher agent into a callable tool using .as_tool(...)
researcher_tool = researcher.as_tool(
    tool_name = "research_information",
    tool_description="Research the web for the travel innformation",
)

# TODO: Print the resulting tool object
print(researcher_tool)