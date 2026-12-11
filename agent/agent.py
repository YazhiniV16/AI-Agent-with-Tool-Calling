
import json
import ollama

from agent.tool_registry import TOOLS, AVAILABLE_FUNCTIONS

MODEL_NAME = "qwen2.5:3b"
MAX_TOOL_ITERATIONS = 5


def run_agent(user_message, messages, tool_callback=None):

    messages.append({
        "role": "user",
        "content": user_message
    })

    for step in range(MAX_TOOL_ITERATIONS):

        response = ollama.chat(
            model=MODEL_NAME,
            messages=messages,
            tools=TOOLS
        )

        messages.append(response.message)

        tool_calls = response.message.tool_calls

        if not tool_calls:
            return response.message.content

        for tool_call in tool_calls:

            function_name = tool_call.function.name
            arguments = tool_call.function.arguments

            if tool_callback:
                tool_callback(
                    function_name,
                    arguments,
                    "Running"
                )

            if function_name not in AVAILABLE_FUNCTIONS:
                result = {"error": "Unknown tool requested"}

            elif not isinstance(arguments, dict):
                result = {"error": "Invalid tool arguments"}

            else:
                try:
                    function_to_call = AVAILABLE_FUNCTIONS[function_name]
                    result = function_to_call(**arguments)

                except Exception as e:
                    result = {"error": str(e)}

            if tool_callback:
                tool_callback(
                    function_name,
                    result,
                    "Completed"
                )

            messages.append({
                "role": "tool",
                "name": function_name,
                "content": json.dumps(result, default=str)
            })

    return "Maximum tool iterations reached. Please try again."
