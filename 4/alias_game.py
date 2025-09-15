import sys
import random
from PySide6 import QtWidgets
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import QFile


class AliasGame:
    def __init__(self):
        ui_file = QFile("alias_game.ui")
        ui_file.open(QFile.ReadOnly)

        loader = QUiLoader()
        self.window = loader.load(ui_file)
        ui_file.close()
        self.total_stones = 0
        self.current_stones = 0
        self.game_active = False
        self.window.start_button.clicked.connect(self.start_game)
        self.window.take1_button.clicked.connect(lambda: self.player_turn(1))
        self.window.take2_button.clicked.connect(lambda: self.player_turn(2))
        self.window.take3_button.clicked.connect(lambda: self.player_turn(3))
        self.update_ui()

    def start_game(self):
        self.total_stones = self.window.stones_spinbox.value()
        self.current_stones = self.total_stones
        self.game_active = True
        self.window.log_text.clear()
        self.add_log(f"Начало игры! В куче {self.total_stones} камней.")
        self.add_log("Ваш ход!")
        self.update_ui()

    def player_turn(self, stones_to_take):
        if not self.game_active:
            return

        if stones_to_take < 1 or stones_to_take > 3:
            self.add_log("Ошибка: можно брать только 1, 2 или 3 камня!")
            return

        if stones_to_take > self.current_stones:
            self.add_log("Ошибка: нельзя взять больше камней, чем есть в куче!")
            return
        self.current_stones -= stones_to_take
        self.add_log(f"Вы взяли {stones_to_take} камней. Осталось: {self.current_stones}")

        if self.current_stones == 0:
            self.game_over("Поздравляем! Вы выиграли!")
            return
        self.computer_turn()

    def computer_turn(self):
        if not self.game_active:
            return
        self.add_log("Ход компьютера...")

        stones_to_take = self.calculate_computer_move()

        self.current_stones -= stones_to_take
        self.add_log(f"Компьютер взял {stones_to_take} камней. Осталось: {self.current_stones}")

        if self.current_stones == 0:
            self.game_over("Компьютер выиграл!")
            return
        self.add_log("Ваш ход!")
        self.update_ui()

    def calculate_computer_move(self):
        remainder = self.current_stones % 4

        if remainder == 0:
            return random.randint(1, min(3, self.current_stones))
        else:
            return remainder

    def game_over(self, message):
        self.game_active = False
        self.add_log(message)
        self.window.status_label.setText(message)
        self.update_ui()

    def add_log(self, message):
        self.window.log_text.append(message)

    def update_ui(self):
        if self.game_active:
            self.window.current_stones_label.setText(f"Текущее количество: {self.current_stones}")
        else:
            self.window.current_stones_label.setText("Текущее количество: -")
        buttons_enabled = self.game_active and self.current_stones > 0
        self.window.take1_button.setEnabled(buttons_enabled)
        self.window.take2_button.setEnabled(buttons_enabled)
        self.window.take3_button.setEnabled(buttons_enabled)
        self.window.stones_spinbox.setEnabled(not self.game_active)

    def show(self):
        self.window.show()


def main():
    app = QtWidgets.QApplication(sys.argv)
    game = AliasGame()
    game.show()
    sys.exit(app.exec())


if __name__ == '__main__':
    main()