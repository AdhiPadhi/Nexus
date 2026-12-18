# Nexus
A lightweight, fully offline AI desktop agent for Windows, powered by fine-tuned sub-1B LLM. Automates system tasks, file management, and terminal operations through natural language, intelligent tool calling, and multi-step execution.


To use Nexus,(*only if u have nvidia gpu)

Install uv:
winget install --id=astral-sh.uv -e

Clone this repo,
git clone https://github.com/AdhiPadhi/Nexus.git
cd Nexus

Install all dependencies,
uv sync

Get access to FunctionGemma,

1. Create a Hugging Face account.
2. Visit FunctionGemma 270M.
3. Accept Google's model license. Hugging Face
4. Authenticate from the terminal by:
uv run hf auth login

Now RUN NEXUS!!:
uv run python -m nexus.main

