from character import Character


class Bard(Character):
    """Bard character with base stats."""

    def description(self):
        """Returns the Bard's description."""
        return "Barth the Bard"

    def magic_resistance(self):
        """Returns the Bard's magic resistance."""
        return 2

    def strength(self):
        """Returns the Bard's strength."""
        return 2