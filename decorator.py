from character import Character
from abc import ABC


class Decorator(Character, ABC):
    """Abstract decorator class for adding items to characters."""

    def __init__(self, character):
        """Initializes with a character to decorate."""
        self.character = character

    def description(self):
        """Returns the character's description."""
        return self.character.description()

    def magic_resistance(self):
        """Returns the character's magic resistance."""
        return self.character.magic_resistance()

    def strength(self):
        """Returns the character's strength."""
        return self.character.strength()