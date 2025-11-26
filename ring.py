from decorator import Decorator


class Ring(Decorator):
    """Ring item that boosts the characters magic resistance by 2. """

    def description(self):
        """Returns the description with ring added."""
        return f"Ringed {self.character.description()}"

    def magic_resistance(self):
        """Returns the magic resistance with the bonus from the ring."""
        return super().magic_resistance() + 2

    def strength(self):
        """Returns the strength"""
        return super().strength()