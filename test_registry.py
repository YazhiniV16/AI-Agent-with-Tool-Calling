
from agent.tool_registry import (
    TOOLS,
    AVAILABLE_FUNCTIONS
)

print("REGISTERED TOOLS")

for tool in TOOLS:

    name = tool["function"]["name"]

    print("-", name)


print("\nAVAILABLE PYTHON FUNCTIONS")

for name in AVAILABLE_FUNCTIONS:

    print("-", name)


print("\nTotal tools:", len(TOOLS))
