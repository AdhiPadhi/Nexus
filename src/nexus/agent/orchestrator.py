from nexus.agent.inference import generate
from nexus.agent.parser import parse
from nexus.core.temp_executor import execute_tool_call


def run_agent(prompt: str):
    output = generate(prompt)
    print("Raw output:", output)

    calls = parse(output)

    results = []

    for call in calls:
        print("Parsed call:", call.model_dump())

        approval = input("Execute this action? (y/n): ")

        if approval.strip().lower() != "y":
            break

        result = execute_tool_call(call)
        results.append(result)

        if not result.success:
            break

    return results