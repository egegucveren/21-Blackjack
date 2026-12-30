from PyQt6.QtWidgets import QApplication
from PyQt6.QtCore import Qt
import sys

from main_window import MainWindow as GameView
from card_widget import CardWidget
from game_logic import Game21
from game_state import Result


class MainWindow(GameView):

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Blackjack")
        self.setGeometry(200, 200, 400, 400)

        self.wins = 0
        self.losses = 0
        self.pushes = 0

        self.game = Game21()
        self.initUI()

    def initUI(self):
        super().initUI()

        self.hitButton.clicked.connect(self.on_hit)
        self.standButton.clicked.connect(self.on_stand)
        self.newRoundButton.clicked.connect(self.on_new_round)

        self.new_round_setup()

    def on_hit(self):

        card = self.game.player_hit()

        if card is None:
            return

        self.add_card(self.playerCardsLayout, card)

        self.playerTotalLabel.setText(
            "Total: " + str(self.game.player_total())
        )

        if self.game.player_total() > 21:
            self.update_dealer_cards(full=True)
            self.end_round()

    def on_stand(self):

        self.game.play_dealer_turn()

        self.update_dealer_cards(full=True)
        self.end_round()

    def on_new_round(self):

        self.game.new_round()
        self.new_round_setup()

    def clear_layout(self, layout):

        while layout.count():
            item = layout.takeAt(0)
            widget = item.widget()

            if widget:
                widget.deleteLater()

    def add_card(self, layout, card_text):

        label = CardWidget(card_text)
        layout.addWidget(label)
        label.setProperty("card", True)

    def update_dealer_cards(self, full=False):

        self.clear_layout(self.dealerCardsLayout)

        for i, card in enumerate(self.game.dealer_hand):
            if i == 0 and not full:
                self.add_card(self.dealerCardsLayout, "??")
            else:
                self.add_card(self.dealerCardsLayout, card)

        if full:
            self.dealerTotalLabel.setText(
                "Total: " + str(self.game.dealer_total())
            )
        else:
            self.dealerTotalLabel.setText(
                "Total: " + str(self.game.dealer_visible_total())
            )

    def new_round_setup(self):

        self.clear_layout(self.playerCardsLayout)
        self.clear_layout(self.dealerCardsLayout)

        self.resultLabel.setText("")
        self.resultLabel.setProperty("outcome", "")

        self.resultLabel.style().unpolish(self.resultLabel)
        self.resultLabel.style().polish(self.resultLabel)

        self.game.deal_initial_cards()

        for card in self.game.player_hand:
            self.add_card(self.playerCardsLayout, card)

        self.update_dealer_cards()

        self.playerTotalLabel.setText(
            "Total: " + str(self.game.player_total())
        )

        self.hitButton.setEnabled(True)
        self.standButton.setEnabled(True)

        self.turnLabel.setText("Your turn")

    def end_round(self):

        self.hitButton.setEnabled(False)
        self.standButton.setEnabled(False)

        result = self.game.state.result

        if result == Result.PLAYER_WIN:
            message = "You win!"
            outcome = "win"

        elif result == Result.DEALER_BUST:
            message = "Dealer busted! You win!"
            outcome = "win"

        elif result == Result.DEALER_WIN:
            message = "Dealer wins!"
            outcome = "lose"

        elif result == Result.PLAYER_BUST:
            message = "You busted!"
            outcome = "lose"

        else:
            message = "Push!"
            outcome = "push"

        if outcome == "win":
            self.wins += 1
        elif outcome == "lose":
            self.losses += 1
        else:
            self.pushes += 1

        self.update_score(
            self.wins, self.losses, self.pushes
        )

        self.resultLabel.setText(message)
        self.resultLabel.setProperty("outcome", outcome)

        self.resultLabel.style().unpolish(self.resultLabel)
        self.resultLabel.style().polish(self.resultLabel)

        self.turnLabel.setText("Round over")


if __name__ == "__main__":

    app = QApplication(sys.argv)
    app.setAttribute(Qt.ApplicationAttribute.AA_DontShowIconsInMenus, False)

    window = MainWindow()
    window.show()

    sys.exit(app.exec())