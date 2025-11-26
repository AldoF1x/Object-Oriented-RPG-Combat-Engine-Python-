from character import Character


class Warrior(Character):
    """Warrior character with base stats."""

    def description(self):
        """Returns the Warrior's description."""
        return "Harcor the Warrior"

    def magic_resistance(self):
        """Returns the Warrior's magic resistance."""
        return 0

    def strength(self):
        """Returns the Warrior's strength."""
        return 4