
from jarvis_core import JarvisCore
from ultron_core import UltronCore
from ai_engine import AIEngine
from memory import MemorySystem


class HybridBrain:

    def __init__(self):
        self.jarvis = JarvisCore()
        self.ultron = UltronCore()
        self.ai = AIEngine()
        self.memory = MemorySystem()

    def process(self, message):

        jarvis_response = self.jarvis.respond(message)
        analysis = self.ultron.analyze(message)

        memories = self.memory.recall(message)

        try:
            ai_response = self.ai.generate_response(
                message,
                memories
            )

            if ai_response and ai_response not in [
                "AI configuration is missing.",
                "Both AI providers are currently unavailable."
            ]:
                final_response = ai_response
            else:
                final_response = jarvis_response

        except Exception as error:
            print("AI Engine error:", error)
            final_response = jarvis_response

        self.memory.remember(message, final_response)

        return {
            "assistant": "JARVIS",
            "response": final_response,
            "ultron_analysis": analysis,
            "memories": memories,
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
ኀ
