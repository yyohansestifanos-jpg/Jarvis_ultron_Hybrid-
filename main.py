
from hybrid_brain import HybridBrain


def start():
    brain = HybridBrain()

    print("=" * 45)
    print("JARVIS-ULTRON HYBRID AI")
    print("Terminal Mode: ONLINE")
    print("Type 'exit' to stop.")
    print("=" * 45)

    while True:
        user_input = input("\nYou: ").strip()

        if user_input.lower() in ["exit", "quit"]:
            print("JARVIS: Shutting down. Goodbye!")
            break

        if not user_input:
            continue

        try:
            result = brain.process(user_input)
            print("\nJARVIS:", result["response"])
            print("\nULTRON:", result["ultron_analysis"])

        except Exception as error:
            print("System error:", error)


if __name__ == "__main__":
    start()

