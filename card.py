# One playing card with a rank, a suit and a value
class Card:
    def __init__(self, rank, suit):
        self.rank = rank
        self.suit = suit

        if rank in ["J", "Q", "K"]:
            self.value = 10
        elif rank == "A":
            # Ace starts as 11, Hand lowers it to 1 if needed
            self.value = 11
        else:
            self.value = int(rank)

    def __str__(self):
        return f"{self.rank}{self.suit}"