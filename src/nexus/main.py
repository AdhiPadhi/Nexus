from nexus.agent.orchestrator import run_agent


def main():
    while True:
        prompt = input("\nYou: ").strip()

        if prompt.lower() == "exit":
            break

        try:
            results = run_agent(prompt)

            if not results:
                print("No actions executed.")

            for result in results:
                print(result.model_dump())

        except Exception as e:
            print("Error:", e)


if __name__ == "__main__":
    main()