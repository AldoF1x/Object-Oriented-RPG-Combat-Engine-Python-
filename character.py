from abc import ABC, abstractmethod
class Character(ABC):
    def description(self):
        pass
    @abstractmethod
    def magic_resistance(self):

        pass

    def strenght(self):
        pass

    def __str__(self):
        """Returns a string with character's description, magic resistance, and strength."""
        return (f"Name: {self.description()}\n"
                f"MR: {self.magic_resistance()}\n"
                f"STR: {self.strength()}")

