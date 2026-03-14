"""CLI entry point for the financial agent."""


def main() -> None:
    """Run a simple REPL for the financial agent."""
    from financial_agent.agent import run_agent

    print("Financial Agent — Ask questions about stocks and companies.")
    print("Examples: 'What is Apple's stock price?', 'Tell me about Microsoft.'")
    print("Type 'quit' or 'exit' to stop. Press Ctrl+C to interrupt.")
    print()

    while True:
        try:
            question = input("You: ").strip()
        except KeyboardInterrupt:
            print("\nGoodbye.")
            break

        if not question:
            continue
        if question.lower() in ("quit", "exit"):
            print("Goodbye.")
            break

        print("\nThinking...")
        try:
            answer = run_agent(question)
        except KeyboardInterrupt:
            print("\nInterrupted.")
            continue
        except Exception as e:
            print(f"Error: {e}")
            continue

        print(f"\nAgent: {answer}\n")
