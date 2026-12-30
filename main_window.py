import sys
import os

from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QLabel,
    QPushButton, QVBoxLayout, QHBoxLayout, QScrollArea
)

from PyQt6.QtCore import Qt
from card_widget import CardWidget


class MainWindow(QMainWindow):

    def initUI(self):

        self.setWindowTitle("Blackjack 21")
        self.resize(700, 560)
        self.setMinimumSize(420, 500)

        gamePanel = QWidget()
        gamePanel.setObjectName("mainPanel")
        self.setCentralWidget(gamePanel)

        screenLayout = QVBoxLayout()
        gamePanel.setLayout(screenLayout)

        screenLayout.setContentsMargins(20, 15, 20, 15)
        screenLayout.setSpacing(10)

        topRow = QHBoxLayout()

        heading = QLabel("BLACKJACK 21")
        heading.setObjectName("title")

        self.themeButton = QPushButton("Light Mode")
        self.themeButton.clicked.connect(self.change_theme)

        topRow.addWidget(heading)
        topRow.addStretch()
        topRow.addWidget(self.themeButton)

        screenLayout.addLayout(topRow)

        dealerRow = QHBoxLayout()

        dealerRow.addWidget(QLabel("Dealer"))
        dealerRow.addStretch()

        self.dealerTotalLabel = QLabel("Total: 0")
        dealerRow.addWidget(self.dealerTotalLabel)

        screenLayout.addLayout(dealerRow)

        self.dealerCardsLayout = self.create_card_area(screenLayout)

        playerRow = QHBoxLayout()

        playerRow.addWidget(QLabel("Player"))
        playerRow.addStretch()

        self.playerTotalLabel = QLabel("Total: 0")
        playerRow.addWidget(self.playerTotalLabel)

        screenLayout.addLayout(playerRow)

        self.playerCardsLayout = self.create_card_area(screenLayout)

        self.turnLabel = QLabel("Your turn")
        self.turnLabel.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.resultLabel = QLabel("")
        self.resultLabel.setObjectName("resultLabel")
        self.resultLabel.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.resultLabel.setWordWrap(True)

        screenLayout.addWidget(self.turnLabel)
        screenLayout.addWidget(self.resultLabel)
        screenLayout.addStretch()

        actionRow = QHBoxLayout()

        self.hitButton = QPushButton("Hit")
        self.hitButton.setObjectName("hitButton")

        self.standButton = QPushButton("Stand")
        self.newRoundButton = QPushButton("New Round")

        actionRow.addWidget(self.hitButton)
        actionRow.addWidget(self.standButton)
        actionRow.addWidget(self.newRoundButton)

        screenLayout.addLayout(actionRow)

        stylePath = os.path.join(
            os.path.dirname(__file__), "styles.qss"
        )

        with open(stylePath, encoding="utf-8") as file:
            self.gameStyle = file.read()

        self.darkMode = True
        self.setObjectName("darkWindow")
        self.setStyleSheet(self.gameStyle)

    def create_card_area(self, screenLayout):

        cardArea = QScrollArea()
        cardArea.setWidgetResizable(True)
        cardArea.setFixedHeight(140)

        cardArea.setVerticalScrollBarPolicy(
            Qt.ScrollBarPolicy.ScrollBarAlwaysOff
        )

        cardPanel = QWidget()
        cardPanel.setObjectName("cardContainer")

        cards = QHBoxLayout()
        cards.setAlignment(Qt.AlignmentFlag.AlignCenter)

        cardPanel.setLayout(cards)
        cardArea.setWidget(cardPanel)

        screenLayout.addWidget(cardArea)

        return cards

    def add_card(self, layout, card_text):
        layout.addWidget(CardWidget(card_text))

    def change_theme(self):

        self.darkMode = not self.darkMode

        if self.darkMode:
            self.setObjectName("darkWindow")
            self.themeButton.setText("Light Mode")
        else:
            self.setObjectName("lightWindow")
            self.themeButton.setText("Dark Mode")

        self.setStyleSheet("")
        self.setStyleSheet(self.gameStyle)


if __name__ == "__main__":

    app = QApplication(sys.argv)

    window = MainWindow()
    window.initUI()

    window.add_card(window.dealerCardsLayout, "??")
    window.add_card(window.dealerCardsLayout, "K♣")

    window.add_card(window.playerCardsLayout, "A♥")
    window.add_card(window.playerCardsLayout, "8♠")

    window.dealerTotalLabel.setText("Total: 10")
    window.playerTotalLabel.setText("Total: 19")

    window.show()

    sys.exit(app.exec())