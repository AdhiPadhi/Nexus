import torch
from transformers import AutoProcessor, AutoModelForCausalLM
from nexus.core.registry import TOOL_DEFINITIONS

MODEL_ID = "google/functiongemma-270m-it"

processor = AutoProcessor.from_pretrained(MODEL_ID)
model = AutoModelForCausalLM.from_pretrained(
    "google/functiongemma-270m-it",
    device_map=0,
    dtype=torch.bfloat16
)
print("Model device:", next(model.parameters()).device)
print("Model dtype:", next(model.parameters()).dtype)

model.eval()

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


def create_messages(prompt: str):
    return [
        {
    "role": "developer",
    "content": (
        "You are a desktop assistant with access to tools. "
        "Never invent argument values. "
        "If an argument depends on the current system state, "
        "first call the appropriate getter tool and wait for its result. "
        "Only modify settings explicitly requested by the user. "
        "Do not generate dependent tool calls together. "
        "After receiving tool results, determine whether further "
        "actions are required."
    ),
    "tools": tools
    },
        {
            "role": "user",
            "content": prompt
        }
    ]


def generate(messages: str | list[dict]):

    if isinstance(messages, str):
        messages = create_messages(messages)

    inputs = processor.apply_chat_template(
        messages,
        tools=tools,
        add_generation_prompt=True,
        return_dict=True,
        return_tensors="pt"
    ).to(model.device)

    import time
    import torch

    if torch.cuda.is_available():
        torch.cuda.synchronize()

    start = time.perf_counter()

    with torch.inference_mode():
        outputs = model.generate(
            **inputs,
            max_new_tokens=128,
            do_sample=False,
            use_cache=True
        )

    if torch.cuda.is_available():
        torch.cuda.synchronize()

    elapsed = time.perf_counter() - start

    input_tokens = inputs["input_ids"].shape[-1]
    generated_tokens = outputs.shape[-1] - input_tokens

    print("Input tokens:", input_tokens)
    print("Generated tokens:", generated_tokens)
    print(f"Inference time: {elapsed:.3f}s")
    print(f"Throughput: {generated_tokens / elapsed:.2f} tokens/s")

    return processor.decode(
        outputs[0][inputs["input_ids"].shape[-1]:],
        skip_special_tokens=False
    )
