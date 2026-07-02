import sys
from PyQt5.QtWidgets import (QApplication, QWidget, QPushButton, QLabel,
                             QGridLayout, QVBoxLayout, QHBoxLayout, QSpacerItem, QSizePolicy)
from PyQt5.QtGui import QFont
from PyQt5.QtCore import Qt


class GridBattle(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Grid Battle: X vs O")
        self.setFixedSize(1000, 1000)

        self.current_player = "X"
        self.board = [""] * 9
        self.score_x = 0
        self.score_o = 0
        self.rounds_to_win = 3

        self.base_cell_style = """
            QPushButton {
                background-color: #211B67;
                color: white;
                border: 3px solid #9B8CFF;
                border-radius: 16px;
            }
            QPushButton:hover {
                background-color: #30298A;
                border: 3px solid #FFD93D;
            }
        """

        self.setStyleSheet("""
            QWidget {
                background-color: #100026;
                color: white;
                font-family: Arial;
            }
        """)

        # ── Title ──────────────────────────────────────────────
        self.title = QLabel("⚡GRID BATTLE⚡")
        self.title.setAlignment(Qt.AlignCenter)
        self.title.setFont(QFont("Arial", 34, QFont.Bold))
        self.title.setFixedHeight(150)
        self.title.setStyleSheet("""
            color: #FFD93D;
            background-color: #24005C;
            border-radius: 18px;
            border: 3px solid #8B5CFF;
            padding: 20px 20px;
            letter-spacing: 2px;
        """)

        # ── Status bar ─────────────────────────────────────────
        self.status = QLabel("Player X starts!")
        self.status.setAlignment(Qt.AlignCenter)
        self.status.setFont(QFont("Arial", 15, QFont.Bold))
        self.status.setFixedHeight(100)
        self.status.setStyleSheet("""
            background-color: #050020;
            border-radius: 14px;
            border: 2px solid #8B5CFF;
            padding: 20px 20px;
        """)

        # ── Score cards ────────────────────────────────────────
        self.player_x_card = QLabel()
        self.player_x_card.setAlignment(Qt.AlignCenter)
        self.player_x_card.setFont(QFont("Arial", 18, QFont.Bold))
        self.player_x_card.setFixedSize(200, 200)
        self.player_x_card.setWordWrap(True)
        self.player_x_card.setStyleSheet("""
            background-color: #003B88;
            color: #4DDCFF;
            border-radius: 18px;
            border: 3px solid #00C2FF;
            padding: 12px 8px;
            qproperty-alignment: AlignCenter;
        """)

        self.player_o_card = QLabel()
        self.player_o_card.setAlignment(Qt.AlignCenter)
        self.player_o_card.setFont(QFont("Arial", 18, QFont.Bold))
        self.player_o_card.setFixedSize(200, 200)
        self.player_o_card.setWordWrap(True)
        self.player_o_card.setStyleSheet("""
            background-color: #77004F;
            color: #FF5FD2;
            border-radius: 18px;
            border: 3px solid #FF3DBE;
            padding: 12px 8px;
            qproperty-alignment: AlignCenter;
        """)

        # ── 3×3 Grid ───────────────────────────────────────────
        self.grid = QGridLayout()
        self.grid.setSpacing(12)
        self.grid.setContentsMargins(0, 0, 0, 0)

        self.buttons = []
        for i in range(9):
            btn = QPushButton("")
            btn.setFont(QFont("Arial", 44, QFont.Bold))
            btn.setFixedSize(140, 140)
            btn.setStyleSheet(self.base_cell_style)
            btn.clicked.connect(lambda checked, idx=i: self.make_move(idx))
            self.buttons.append(btn)
            self.grid.addWidget(btn, i // 3, i % 3)

        self.update_score()

        # ── Centre column: status + grid ───────────────────────
        center_layout = QVBoxLayout()
        center_layout.setSpacing(16)
        center_layout.setContentsMargins(0, 0, 0, 0)
        center_layout.addWidget(self.status)
        center_layout.addLayout(self.grid)

        # ── Battle row: X card | grid | O card ─────────────────
        battle_layout = QHBoxLayout()
        battle_layout.setSpacing(28)
        battle_layout.setContentsMargins(0, 0, 0, 0)
        battle_layout.addWidget(self.player_x_card, alignment=Qt.AlignVCenter)
        battle_layout.addLayout(center_layout)
        battle_layout.addWidget(self.player_o_card, alignment=Qt.AlignVCenter)

        # ── Bottom buttons ─────────────────────────────────────
        self.restart_button = QPushButton("🔁  Restart")
        self.restart_button.setFont(QFont("Arial", 11, QFont.Bold))
        self.restart_button.setFixedSize(170, 54)
        self.restart_button.setStyleSheet("""
            QPushButton {
                background-color: #FFD93D;
                color: #3B2300;
                border: 3px solid #FF9F1C;
                border-radius: 16px;
            }
            QPushButton:hover {
                background-color: #FFE66D;
            }
        """)
        self.restart_button.clicked.connect(self.restart_round)

        bottom_layout = QHBoxLayout()
        bottom_layout.setSpacing(14)
        bottom_layout.setContentsMargins(0, 0, 0, 0)
        bottom_layout.addStretch(1)
        bottom_layout.addWidget(self.restart_button)
        bottom_layout.addStretch(1)

        # ── Tip bar ────────────────────────────────────────────
        self.tip = QLabel("🏆 3 in a row wins the round | 👑 First to 3 rounds wins the battle")
        self.tip.setAlignment(Qt.AlignCenter)
        self.tip.setFont(QFont("Arial", 11, QFont.Bold))
        self.tip.setFixedHeight(48)
        self.tip.setStyleSheet("""
            background-color: #050020;
            border-radius: 12px;
            border: 2px solid #3D2C8D;
            padding: 0 16px;
        """)

        # ── Main layout ────────────────────────────────────────
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(32, 24, 32, 24)
        main_layout.setSpacing(20)
        main_layout.addWidget(self.title)
        main_layout.addLayout(battle_layout)
        main_layout.addLayout(bottom_layout)
        main_layout.addWidget(self.tip)

        self.setLayout(main_layout)

    # ── Helper: small purple button ────────────────────────────
    def _small_btn(self, text):
        btn = QPushButton(text)
        btn.setFont(QFont("Arial", 13, QFont.Bold))
        btn.setFixedSize(148, 54)
        btn.setStyleSheet("""
            QPushButton {
                background-color: #6C2BD9;
                color: white;
                border: 2px solid #A855F7;
                border-radius: 14px;
            }
            QPushButton:hover {
                background-color: #7C3AED;
            }
        """)
        return btn

    # ── Game logic ─────────────────────────────────────────────
    def make_move(self, index):
        if self.board[index] != "":
            return

        self.board[index] = self.current_player

        if self.current_player == "X":
            self.buttons[index].setText("X")
            self.buttons[index].setStyleSheet("""
                QPushButton {
                    background-color: #003B88;
                    color: #4DDCFF;
                    border: 3px solid #00C2FF;
                    border-radius: 16px;
                }
            """)
        else:
            self.buttons[index].setText("O")
            self.buttons[index].setStyleSheet("""
                QPushButton {
                    background-color: #77004F;
                    color: #FF5FD2;
                    border: 3px solid #FF3DBE;
                    border-radius: 16px;
                }
            """)

        winner = self.check_winner()

        if winner:
            if winner == "X":
                self.score_x += 1
            else:
                self.score_o += 1
            self.update_score()
            self.disable_buttons()

            if self.score_x == self.rounds_to_win:
                self.status.setText("💙X wins the battle!")
            elif self.score_o == self.rounds_to_win:
                self.status.setText("💖O wins the battle!")
            else:
                self.status.setText(f"🏆 Player {winner} wins the round!")

        elif "" not in self.board:
            self.status.setText("😵  Draw!")
        else:
            self.switch_player()

    def switch_player(self):
        if self.current_player == "X":
            self.current_player = "O"
            self.status.setText("Player O's turn!")
        else:
            self.current_player = "X"
            self.status.setText("Player X's turn!")

    def check_winner(self):
        combos = [
            [0,1,2],[3,4,5],[6,7,8],
            [0,3,6],[1,4,7],[2,5,8],
            [0,4,8],[2,4,6],
        ]
        for combo in combos:
            a, b, c = combo
            if self.board[a] == self.board[b] == self.board[c] and self.board[a] != "":
                self.highlight_winner(combo)
                return self.board[a]
        return None

    def highlight_winner(self, combo):
        for idx in combo:
            self.buttons[idx].setStyleSheet("""
                QPushButton {
                    background-color: #FFD93D;
                    color: #1a0a00;
                    border: 4px solid white;
                    border-radius: 16px;
                }
            """)

    def disable_buttons(self):
        for btn in self.buttons:
            btn.setEnabled(False)

    def restart_round(self):
        self.board = [""] * 9
        self.current_player = "X"
        self.status.setText("Player X starts!")
        for btn in self.buttons:
            btn.setText("")
            btn.setEnabled(True)
            btn.setStyleSheet(self.base_cell_style)

    def update_score(self):
        self.player_x_card.setText(f"❌  X\n\nScore\n{self.score_x}")
        self.player_o_card.setText(f"⭕  O\n\nScore\n{self.score_o}")


app = QApplication(sys.argv)
game = GridBattle()
game.show()
sys.exit(app.exec_())