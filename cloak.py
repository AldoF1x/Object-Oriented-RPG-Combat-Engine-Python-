from decorator import Decorator


class Cloak(Decorator):
    """Cloak item that adds plus 1 to magic resistance and strength"""

    def description(self):
        """Returns the description with cloak added."""
        return f"Cloaked {self.character.description()}"

    def magic_resistance(self):
        """Returns the magic resistance with the cloak bonus."""
        return super().magic_resistance() + 1

    def strength(self):
        """Returns the strength with cloak bonus."""
        return super().strength() + 1