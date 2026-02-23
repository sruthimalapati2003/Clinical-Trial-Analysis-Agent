class ClinicalMemory:
    """
    Simple session-level analytical memory.
    Stores outputs of tools during agent execution.
    """

    def __init__(self):
        self.storage = {}

    def update(self, key: str, value):
        self.storage[key] = value

    def get(self, key: str):
        return self.storage.get(key)

    def clear(self):
        self.storage = {}

    def get_all(self):
        return self.storage
