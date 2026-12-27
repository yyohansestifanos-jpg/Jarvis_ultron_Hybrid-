
import json
import os


class MemorySystem:

    def __init__(self, filename="memory.json"):
        self.filename = filename
        self.memories = self.load()

    def load(self):
        if os.path.exists(self.filename):
            try:
                with open(self.filename, "r") as file:
                    return json.load(file)
            except (json.JSONDecodeError, OSError):
                return []

        return []

    def save(self):
        with open(self.filename, "w") as file:
            json.dump(self.memories, file, indent=4)

    def remember(self, information):
        information = information.strip()

        if not information:
            return "Nothing to remember."

        if information not in self.memories:
            self.memories.append(information)
            self.save()
            return "Memory saved successfully."

        return "This information is already remembered."

    def recall(self):
        return self.memories

    def forget_all(self):
        self.memories = []
        self.save()
        return "All memories cleared."


if __name__ == "__main__":
    memory = MemorySystem()

    print(memory.remember("Jarvis-Ultron Hybrid AI project"))
    print("Saved memories:", memory.recall())
