import re
import json

from nexus.core.schemas import ToolCall


def parse(output: str) -> list[ToolCall]:
    calls = []

    pattern = (
        r"<start_function_call>\s*call:(\w+)\s*\{"
        r"((?:<escape>.*?<escape>|[^<])*?)"
        r"\}\s*<end_function_call>"
    )

    matches = re.findall(pattern, output, re.DOTALL)

    for name, raw_args in matches:
        arguments = {}

        # convert FunctionGemma strings into JSON strings
        raw_args = re.sub(
            r"<escape>(.*?)<escape>",
            lambda m: json.dumps(m.group(1)),
            raw_args,
            flags=re.DOTALL
        )

        # convert unquoted argument names into JSON keys
        raw_args = re.sub(
            r'("(?:\\.|[^"\\])*")|(\b\w+)\s*:',
            lambda m: m.group(1) if m.group(1)
            else f'"{m.group(2)}":',
            raw_args
        )

        arguments = json.loads("{" + raw_args + "}")

        calls.append(
            ToolCall(
                name=name,
                arguments=arguments
            )
        )

    if output.count("<start_function_call>") != len(calls):
        raise ValueError("Malformed function call")

    if output.count("<end_function_call>") != len(calls):
        raise ValueError("Malformed function call")

    return calls