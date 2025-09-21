# src/interfaces/base_interface.py
from abc import ABC, abstractmethod

class USSDInterface(ABC):
    @abstractmethod
    def display(self) -> str:
        pass

    @abstractmethod
    def handle_input(self, user_input: str):
        pass
