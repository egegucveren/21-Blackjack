# The cards held by the player or the dealer
class Hand:
    def __init__(self):
        self.cards = []

    def add(self, card):
        self.cards.append(card)

    def total(self):
        total = sum(card.value for card in self.cards)

        aces = sum(1 for card in self.cards if card.rank == "A")

        # Count aces as 1 instead of 11 while the hand is over 21
        while total > 21 and aces > 0:
            total -= 10
            aces -= 1

        return total

    def is_bust(self):
        return self.total() > 21