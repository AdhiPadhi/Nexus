from nexus.agent.orchestrator import run_agent


def main():
    while True:
        prompt = input("\nYou: ").strip()

        if prompt.lower() == "exit":
            break

        if not prompt:
            continue

        response = run_agent(prompt)
        print("Nexus:", response)


if __name__ == "__main__":
    main()