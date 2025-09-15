import sys
from PySide6 import QtWidgets
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import QFile


class TextFlagApp:
    def __init__(self):
        ui_file = QFile("text_flag.ui")
        ui_file.open(QFile.ReadOnly)

        loader = QUiLoader()
        self.window = loader.load(ui_file)
        ui_file.close()
        self.window.setFixedSize(self.window.size())
        self.window.draw_button.clicked.connect(self.draw_flag)
        self.strip1_group = QtWidgets.QButtonGroup(self.window)
        self.strip1_group.addButton(self.window.red1_radio)
        self.strip1_group.addButton(self.window.blue1_radio)
        self.strip1_group.addButton(self.window.green1_radio)
        self.strip1_group.addButton(self.window.white1_radio)
        self.strip1_group.addButton(self.window.black1_radio)
        self.strip2_group = QtWidgets.QButtonGroup(self.window)
        self.strip2_group.addButton(self.window.red2_radio)
        self.strip2_group.addButton(self.window.blue2_radio)
        self.strip2_group.addButton(self.window.green2_radio)
        self.strip2_group.addButton(self.window.white2_radio)
        self.strip2_group.addButton(self.window.black2_radio)
        self.strip3_group = QtWidgets.QButtonGroup(self.window)
        self.strip3_group.addButton(self.window.red3_radio)
        self.strip3_group.addButton(self.window.blue3_radio)
        self.strip3_group.addButton(self.window.green3_radio)
        self.strip3_group.addButton(self.window.white3_radio)
        self.strip3_group.addButton(self.window.black3_radio)
        self.window.red1_radio.setChecked(True)
        self.window.white2_radio.setChecked(True)
        self.window.blue3_radio.setChecked(True)

    def get_color_name(self, radio_button):
        if radio_button:
            text = radio_button.text().lower()
            if 'красный' in text:
                return 'Красный'
            elif 'синий' in text:
                return 'Синий'
            elif 'зеленый' in text:
                return 'Зеленый'
            elif 'белый' in text:
                return 'Белый'
            elif 'черный' in text:
                return 'Черный'
        return 'Неизвестный'

    def draw_flag(self):
        color1 = self.get_color_name(self.strip1_group.checkedButton())
        color2 = self.get_color_name(self.strip2_group.checkedButton())
        color3 = self.get_color_name(self.strip3_group.checkedButton())
        message = f"{color1}, {color2}, {color3}"
        self.window.result_label.setText(message)

    def show(self):
        self.window.show()


def main():
    app = QtWidgets.QApplication(sys.argv)
    text_flag = TextFlagApp()
    text_flag.show()
    sys.exit(app.exec())

if __name__ == '__main__':
    main()