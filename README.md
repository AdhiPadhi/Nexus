# Nexus

A lightweight, locally running AI desktop agent for Windows, powered by Google's FunctionGemma 270M. Nexus automates system tasks, file management, and terminal operations through natural language, intelligent tool calling, and multi-step execution.

## Features

- **Display Control** — Adjust screen brightness using natural language.
- **Audio Control** — Control system volume, mute, and unmute audio.
- **Application Management** — Launch installed applications.
- **File Management** — Create, locate, and open files and folders.
- **Wi-Fi Management** — Discover available networks and manage connections.
- **Bluetooth Management** — Discover and manage supported Bluetooth devices.
- **Terminal Operations** — Execute shell commands and interpret their output.
- **Multi-Tool Calling** — Perform multiple actions from a single instruction.
- **Local Inference** — Run the language model directly on your device.
- **Execution Approval** — Review and approve actions before execution.

## Prerequisites

- Windows 10/11
- NVIDIA GPU with compatible CUDA drivers
- [Git](https://git-scm.com/downloads)
- [Hugging Face account](https://huggingface.co/join)

> [!IMPORTANT]
> The current version of Nexus requires a compatible NVIDIA GPU.
> An internet connection is required during initial setup to download dependencies and model weights.

## Installation

### 1. Install uv

Nexus uses [uv](https://docs.astral.sh/uv/) for Python environment and dependency management.

Open PowerShell and run:

```powershell
winget install --id=astral-sh.uv -e
```

Verify the installation:

```powershell
uv --version
```

### 2. Clone the repository

```powershell
git clone https://github.com/AdhiPadhi/Nexus.git
cd Nexus
```

### 3. Install dependencies

```powershell
uv sync
```

This automatically creates a virtual environment and installs the required dependencies.

### 4. Configure Hugging Face access

Nexus uses [FunctionGemma 270M](https://huggingface.co/google/functiongemma-270m-it) for local inference.

1. Create a [Hugging Face account](https://huggingface.co/join).
2. Visit the [FunctionGemma model page](https://huggingface.co/google/functiongemma-270m-it).
3. Review and accept Google's model license.
4. Authenticate through the terminal.

```powershell
uv run hf auth login
```

Follow the authentication instructions.

### 5. Verify GPU availability

```powershell
uv run python -c "import torch; print(torch.cuda.is_available())"
```

Expected output:

```text
True
```

## Running Nexus

Start Nexus from the project root:

```powershell
uv run python -m nexus.main
```

The model weights will be downloaded automatically during the first run and cached locally for subsequent sessions.

## Usage Examples

Once Nexus is running, interact with it using natural language.

```text
You: Set my brightness to 60%

You: Increase my volume by 15%

You: Open Calculator

You: Show available Wi-Fi networks

You: Create a folder named Projects on my Desktop

You: Set brightness to 40% and open Notepad
```

### Example Execution

```text
You: Set my brightness to 60%

Tool: set_brightness
Arguments: {'level': 60}

Execute this action? (y/n): y

Result: {'success': True, 'data': {'brightness': 60}, 'error': None}

Nexus: The brightness has been successfully set to 60%.
```

Enter `exit` to terminate the session.

## Tech Stack

| Component | Technology |
|-----------|------------|
| Language | Python |
| Language Model | FunctionGemma 270M |
| Inference | PyTorch, Hugging Face Transformers |
| Hardware Acceleration | NVIDIA CUDA |
| Schema Validation | Pydantic, JSON Schema |
| Dependency Management | uv |
| Operating System | Windows |

## Privacy and Safety

- Model inference runs locally on your device.
- No external LLM API key is required.
- Basic offline operations are available after the initial setup.
- Tool calls require user confirmation before execution.

> [!WARNING]
> Nexus is under active development. AI-generated tool calls may contain incorrect arguments or unintended actions. Always review requested actions before approving execution.

## Roadmap

- [ ] Fine-tuning using synthetic tool-calling datasets
- [ ] Improved dependent and multi-step tool execution
- [ ] Automated evaluation using DeepEval
- [ ] Retrieval-augmented terminal command generation
- [ ] Inference latency optimization
- [ ] CPU inference support
- [ ] Graphical user interface
