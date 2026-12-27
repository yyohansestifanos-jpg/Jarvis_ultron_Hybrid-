
class JarvisCore:
    def __init__(self):
        self.name = "JARVIS"
        self.status = "Online"

    def greet(self):
        return "Hello! I am JARVIS, your personal AI assistant."

    def respond(self, message):
        message = message.lower().strip()

        if message in ["hi", "hello", "hey"]:
            return "Hello! How can I help you today?"

        elif "your name" in message:
            return "I am JARVIS, part of the Jarvis-Ultron Hybrid AI."

        elif "status" in message:
            return "JARVIS Core is online and ready."

        elif "help" in message:
            return "I can chat, assist with tasks and coordinate with ULTRON."

        return "I received your message: " + message


if __name__ == "__main__":
    jarvis = JarvisCore()
    print(jarvis.greet())
    print(jarvis.respond("How are you?"))
