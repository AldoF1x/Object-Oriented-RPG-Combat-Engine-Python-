from decorator import Decorator


class Shield(Decorator):
    """Shield item that boosts character's strength."""

    def description(self):
        """Returns the description with shield added."""
        return f"Shielded {self.character.description()}"

    def magic_resistance(self):
        """Returns the magic resistance."""
        return super().magic_resistance()
    def strength(self):
        """Returns the strength with shield bonus."""
        return super().strength() + 2