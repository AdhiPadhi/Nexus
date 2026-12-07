import torch
from transformers import AutoProcessor, AutoModelForCausalLM
from nexus.core.registry import TOOL_DEFINITIONS


MODEL_ID = "google/functiongemma-270m-it"

processor = AutoProcessor.from_pretrained(MODEL_ID)
model = AutoModelForCausalLM.from_pretrained(MODEL_ID)

model.eval()


def generate(prompt: str):

    tools = [
        {
            "type": "function",
            "function": {
                "name": tool.name,
                "description": tool.description,
                "parameters": tool.parameters
            }
        }
        for tool in TOOL_DEFINITIONS.values()
    ]

    messages = [
        {
            "role": "developer",
            "content": "You are a model that can do function calling with the following functions"
        },
        {
            "role": "user",
            "content": prompt
        }
    ]

    inputs = processor.apply_chat_template(
        messages,
        tools=tools,
        add_generation_prompt=True,
        return_dict=True,
        return_tensors="pt"
    ).to(model.device)

    with torch.inference_mode():
        outputs = model.generate( # type: ignore
            **inputs,
            max_new_tokens=128,
            do_sample=False
        )

    return processor.decode(
        outputs[0][inputs["input_ids"].shape[-1]:],
        skip_special_tokens=False
    )


if __name__ == "__main__":
    while True:
        prompt = input("You: ")

        if prompt == "exit":
            break

        print(generate(prompt))