from character import Character


class Wizard(Character):
    """Wizard character with base stats."""

    def description(self):
        """Returns the Wizard's description."""
        return "Altar the Wizard"

    def magic_resistance(self):
        """Returns the Wizard's magic resistance."""
        return 3

    def strength(self):
        """Returns the Wizard's strength."""
        return 1