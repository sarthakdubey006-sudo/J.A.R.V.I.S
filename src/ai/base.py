from abc import ABC, abstractmethod


class AIProvider(ABC):

    name = "Unknown"

    @abstractmethod
    def ask(self, history: list[dict]) -> str:
        pass