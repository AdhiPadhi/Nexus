# NEXUS — System Architecture

## 1. Overview

NEXUS is a lightweight, offline AI desktop agent that converts natural-language instructions into operating system actions using a specialized local language model.

## 2. Architecture Diagram

```mermaid
flowchart TD
    A[User] --> B[User Interface]
    B <--> C[Agent Orchestrator]
    C <--> D[Local LLM]
    C <--> E[Tool Executor]
    E <--> F[Python System Tools]
    F <--> G[Windows OS]
```

## 3. Core Components

| Component | Responsibility |
|---|---|
| User Interface | Accept user instructions and display results |
| Local LLM | Select appropriate tools and generate arguments |
| Agent Orchestrator | Manage tool calls, execution results and multi-step tasks |
| Tool Registry | Store available tools and their definitions |
| Tool Executor | Validate and execute tool calls |
| Permission Manager | Prevent unauthorized or dangerous operations |
| System Tools | Interact with Windows through Python and system APIs |

## 4. Technology Stack

| Component | Technology |
|---|---|
| Language | Python |
| Local LLM | FunctionGemma 270M |
| Model Training | SFT, LoRA |
| Synthetic Data | NeMo Data Designer |
| Inference | Hugging Face Transformers initially |
| Backend | FastAPI |
| Frontend | React |
| Desktop Application | Tauri |
| Validation | Pydantic |
| Storage | SQLite |
| Testing | Pytest |
| Package Management | uv |

## 5. Request Execution Flow

1. User submits a natural-language instruction.
2. The agent passes the instruction and available tool definitions to the LLM.
3. The LLM generates a structured tool call.
4. The executor validates the tool name, arguments and permissions.
5. The corresponding Python function is executed.
6. The execution result is returned to the agent.
7. The agent determines whether another tool call is needed.
8. The final result is presented to the user.

## 6. Component Ownership

### Adithya S — AI/ML

- Local model inference
- Tool-call parsing
- Agent orchestration
- Synthetic dataset generation
- Fine-tuning
- Model evaluation

### Abhinav Singh — Systems and Application

- Python system tools
- Tool registry and executor
- Permission management
- Backend API
- Desktop frontend

### Shared

- Tool contracts
- Architecture decisions
- Integration testing
- Documentation

## 7. Security Principles

- All tool calls must pass through the executor.
- Arguments must be validated before execution.
- Destructive operations require explicit user approval.
- Arbitrary model-generated commands must not be executed without validation.
- Execution results must be verified.
- The agent must have a maximum tool-call limit per request.

## 8. Initial Development Milestone

Build a CLI-based agent capable of controlling brightness, retrieving system information, searching files and opening applications using a local language model.

Desktop UI development and model fine-tuning will follow baseline testing.