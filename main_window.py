import os

from PyQt6.QtWidgets import (
    QMainWindow, QWidget, QLabel, QPushButton,
    QVBoxLayout, QHBoxLayout, QScrollArea
)

from PyQt6.QtCore import Qt
from PyQt6.QtGui import QIcon
from card_widget import CardWidget


# Builds the window and its widgets, app.py adds the button actions
class MainWindow(QMainWindow):

    def initUI(self):

        self.setWindowTitle("Blackjack")
        self.resize(750, 650)
        self.setMinimumSize(440, 620)

        gamePanel = QWidget()
        gamePanel.setObjectName("mainPanel")
        self.setCentralWidget(gamePanel)

        screenLayout = QVBoxLayout()
        gamePanel.setLayout(screenLayout)

        screenLayout.setContentsMargins(12, 12, 12, 12)
        screenLayout.setSpacing(8)

        topRow = QHBoxLayout()

        # Same width as the theme button, keeps the title centred
        emptySpace = QWidget()
        emptySpace.setFixedWidth(120)

        heading = QLabel("Blackjack")
        heading.setObjectName("title")
        heading.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # ADDITIONAL FEATURE: light/dark theme button
        self.themeButton = QPushButton("Light Mode")
        self.themeButton.setFixedWidth(120)
        self.themeButton.clicked.connect(self.change_theme)

        topRow.addWidget(emptySpace)
        topRow.addWidget(heading, 1)
        topRow.addWidget(self.themeButton)

        screenLayout.addLayout(topRow)

        # ADDITIONAL FEATURE: win/loss/push tracker
        self.scoreLabel = QLabel(
            "Wins: 0  |  Losses: 0  |  Pushes: 0"
        )

        self.scoreLabel.setObjectName("scoreLabel")
        self.scoreLabel.setAlignment(Qt.AlignmentFlag.AlignCenter)

        screenLayout.addWidget(self.scoreLabel)

        # Table with both hands and the round messages
        tablePanel = QWidget()
        tablePanel.setObjectName("tablePanel")

        tableLayout = QVBoxLayout()
        tablePanel.setLayout(tableLayout)

        tableLayout.setContentsMargins(12, 12, 12, 12)
        tableLayout.setSpacing(6)

        dealerName = QLabel("Dealer")
        dealerName.setObjectName("handName")
        dealerName.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.dealerTotalLabel = QLabel("Total: 0")
        self.dealerTotalLabel.setAlignment(Qt.AlignmentFlag.AlignCenter)

        tableLayout.addWidget(dealerName)
        tableLayout.addWidget(self.dealerTotalLabel)

        self.dealerCardsLayout = self.create_card_area(tableLayout)

        tableLayout.addStretch()

        playerName = QLabel("Player")
        playerName.setObjectName("handName")
        playerName.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.playerTotalLabel = QLabel("Total: 0")
        self.playerTotalLabel.setAlignment(Qt.AlignmentFlag.AlignCenter)

        tableLayout.addWidget(playerName)
        tableLayout.addWidget(self.playerTotalLabel)

        self.playerCardsLayout = self.create_card_area(tableLayout)

        self.turnLabel = QLabel("Your turn")
        self.turnLabel.setObjectName("turnLabel")
        self.turnLabel.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.resultLabel = QLabel("")
        self.resultLabel.setObjectName("resultLabel")
        self.resultLabel.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.resultLabel.setWordWrap(True)
        self.resultLabel.setMinimumHeight(24)

        tableLayout.addWidget(self.turnLabel)
        tableLayout.addWidget(self.resultLabel)

        screenLayout.addWidget(tablePanel, 1)

        # Hit, Stand and New Round buttons
        actionRow = QHBoxLayout()

        self.hitButton = QPushButton("Hit")
        self.hitButton.setObjectName("hitButton")

        self.standButton = QPushButton("Stand")
        self.standButton.setObjectName("standButton")

        self.newRoundButton = QPushButton("New Round")
        self.newRoundButton.setObjectName("newRoundButton")

        iconPath = os.path.join(os.path.dirname(__file__), "assets")
        self.hitButton.setIcon(QIcon(os.path.join(iconPath, "hit.svg")))
        self.standButton.setIcon(QIcon(os.path.join(iconPath, "stand.svg")))
        self.newRoundButton.setIcon(QIcon(os.path.join(iconPath, "new_round.svg")))

        actionRow.addWidget(self.hitButton)
        actionRow.addWidget(self.standButton)
        actionRow.addWidget(self.newRoundButton)

        screenLayout.addLayout(actionRow)

        stylePath = os.path.join(
            os.path.dirname(__file__), "assets", "styles.qss"
        )

        with open(stylePath, encoding="utf-8") as file:
            self.gameStyle = file.read()

        self.darkMode = True
        self.setObjectName("darkWindow")
        self.setStyleSheet(self.gameStyle)

        # Don't let the window get too small for its contents
        minimum = self.minimumSizeHint()

        self.setMinimumSize(
            max(440, minimum.width()),
            max(620, minimum.height())
        )

    def create_card_area(self, screenLayout):

        # Scrolls sideways when the cards don't fit
        cardArea = QScrollArea()
        cardArea.setWidgetResizable(True)
        cardArea.setFixedHeight(132)

        cardArea.setVerticalScrollBarPolicy(
            Qt.ScrollBarPolicy.ScrollBarAlwaysOff
        )

        cardPanel = QWidget()
        cardPanel.setObjectName("cardContainer")

        cards = QHBoxLayout()
        cards.setAlignment(Qt.AlignmentFlag.AlignCenter)
        cards.setContentsMargins(0, 0, 0, 0)
        cards.setSpacing(6)

        cardPanel.setLayout(cards)
        cardArea.setWidget(cardPanel)

        screenLayout.addWidget(cardArea)

        return cards

    def add_card(self, layout, card_text):
        layout.addWidget(CardWidget(card_text))

    # ADDITIONAL FEATURE: switches between light and dark mode
    def change_theme(self):

        self.darkMode = not self.darkMode

        if self.darkMode:
            self.setObjectName("darkWindow")
            self.themeButton.setText("Light Mode")
        else:
            self.setObjectName("lightWindow")
            self.themeButton.setText("Dark Mode")

        # Reload the stylesheet so the new window name takes effect
        self.setStyleSheet("")
        self.setStyleSheet(self.gameStyle)

    # ADDITIONAL FEATURE: shows the wins, losses and pushes so far
    def update_score(self, wins, losses, pushes):

        self.scoreLabel.setText(
            "Wins: " + str(wins) +
            "  |  Losses: " + str(losses) +
            "  |  Pushes: " + str(pushes)
        )