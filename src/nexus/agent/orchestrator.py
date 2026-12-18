from nexus.agent.inference import generate, create_messages
from nexus.agent.parser import parse
from nexus.core.temp_executor import execute_tool_call


def run_agent(prompt: str, max_steps: int = 5) -> str:

    messages = create_messages(prompt)
    previous_calls = None

    for step in range(max_steps + 1):

        # Generate model response
        output = generate(messages)
        

        # Extract tool calls
        calls = parse(output)

        # No tool calls means a possible final response
        if not calls:
            if "<start_function_call>" in output:
                return "Unable to parse the generated tool call."

            return output.removesuffix("<end_of_turn>").strip()
        print(f"\nStep {step + 1}: {output}")

        # Prevent excessive execution rounds
        if step == max_steps:
            return "Maximum execution steps reached."

        # Prevent identical consecutive tool calls
        current_calls = [call.model_dump() for call in calls]

        if current_calls == previous_calls:
            return "Repeated tool calls detected. Stopping execution."

        previous_calls = current_calls

        # Store assistant's tool calls in history
        messages.append({
            "role": "assistant",
            "tool_calls": [
                {
                    "type": "function",
                    "function": {
                        "name": call.name,
                        "arguments": call.arguments
                    }
                }
                for call in calls
            ]
        })

        responses = []

        # Execute all generated tool calls
        for call in calls:

            print("Tool:", call.name)
            print("Arguments:", call.arguments)

            approval = input("Execute this action? (y/n): ")

            if approval.strip().lower() != "y":
                return "Execution cancelled by user."

            result = execute_tool_call(call)

            print("Result:", result.model_dump())

            responses.append({
                "name": call.name,
                "response": result.model_dump(mode="json")
            })

        # Feed execution results back to the model
        messages.append({
            "role": "tool",
            "content": responses
        })

    return "Unable to complete the task."