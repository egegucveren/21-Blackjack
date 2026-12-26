"""
dealer.py - The dealer (computer player) for the card game '21'.

Holds the dealer's hand, whether their first card is still face down,
and the required dealer policy: hit while the total is below 17,
stand on 17 or more. Does not import PyQt6.

Uses Person 1's classes:
- Hand: .add(card), .total(), .cards, .is_bust()
- Deck: .draw() -> Card
"""

from hand import Hand


class Dealer:
    """
    The dealer's side of a round.

    Attributes:
        hand (Hand): the dealer's cards; hand.cards[0] is the face-down card.
        hole_card_hidden (bool): True until the face-down card is revealed.
    """

    # Dealer policy from the brief: stand once the total reaches this value
    STAND_ON = 17

    def __init__(self):
        # Start with an empty hand, ready for a new round
        self.reset()

    def reset(self):
        """
        Prepare for a new round: empty hand, first card hidden again.
        """

        # Start the round with no cards in the dealer's hand
        self.hand = Hand()
        
        # The dealer's first card stays face down until the player stands
        self.hole_card_hidden = True

    def take_card(self, card):
        """
        Add one card to the dealer's hand.

        Parameters:
            card (Card): the card drawn from the deck.
        """
        self.hand.add(card)

    def reveal_hole_card(self):
        """
        Turn the face-down card face up (called when the player stands or busts).
        """

        self.hole_card_hidden = False
        

    def total(self):
        """
        Returns:
            int: the total of the dealer's full hand, hidden card included.
        """

        # Hand already counts Aces the best way, so just ask it
        return self.hand.total()

    def visible_total(self):
        """
        Total of only the cards the player can see, for the scoreboard.
        While the first card is hidden it is left out, so its value stays secret.

        Returns:
            int: the visible total.
        """
        # Nothing is hidden anymore, so show the full total
        if not self.hole_card_hidden:
            return self.total()

        # Copy every card except the hidden first one into a temporary hand
        visible_hand = Hand()
        for card in self.hand.cards[1:]:
            visible_hand.add(card)

        return visible_hand.total()

    def should_hit(self):
        """
        The dealer policy: hit while the total is below 17.
        Aces are already counted optimally by Hand.total(),
        so a 'soft 17' (A + 6) stands.

        Returns:
            bool: True if the dealer must take another card.
        """
        # Hit below 17, stand on 17 or more
        return self.total() < self.STAND_ON

    def play(self, deck):
        """
        Play the dealer's whole turn: reveal the hidden card, then keep
        drawing from the deck while should_hit() is True.

        Parameters:
            deck (Deck): the deck to draw from.

        Returns:
            list[Card]: the cards drawn this turn, so the UI can show them.
        """
        # The dealer's turn starts by showing the hidden card
        self.reveal_hole_card()

        # Remember the new cards so the UI can display them
        drawn = []

        # Keep drawing until the total reaches 17 or more
        while self.should_hit():
            card = deck.draw()
            self.take_card(card)
            drawn.append(card)

        return drawn
