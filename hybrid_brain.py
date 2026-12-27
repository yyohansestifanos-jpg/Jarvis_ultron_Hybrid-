
from jarvis_core import JarvisCore
from ultron_core import UltronCore


class HybridBrain:

    def __init__(self):
        self.jarvis = JarvisCore()
        self.ultron = UltronCore()

    def process(self, message):

        jarvis_response = self.jarvis.respond(message)

        analysis = self.ultron.analyze(message)

        return {
            "assistant": "JARVIS",
            "response": jarvis_response,
            "ultron_analysis": analysis,
            "system": "HYBRID ONLINE"
        }


if __name__ == "__main__":

    brain = HybridBrain()

    print("JARVIS-ULTRON HYBRID BRAIN")
    print("System initialized successfully!")

    while True:
        user_input = input("\nYou: ")

        if user_input.lower() in ["exit", "quit"]:
            print("Hybrid AI shutting down.")
            break

        result = brain.process(user_input)

        print("\nJARVIS:", result["response"])
        print("\nULTRON:", result["ultron_analysis"])
