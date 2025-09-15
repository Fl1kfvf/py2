import sys
from PySide6 import QtWidgets, QtCore
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import QFile, QDateTime


class DailyPlanner:
    def __init__(self):
        ui_file = QFile("daily_planner.ui")
        ui_file.open(QFile.ReadOnly)

        loader = QUiLoader()
        self.window = loader.load(ui_file)
        ui_file.close()
        self.window.add_button.clicked.connect(self.add_event)
        self.window.clear_button.clicked.connect(self.clear_events)
        self.events = []
        self.window.time_edit.setTime(QtCore.QTime.currentTime())

    def add_event(self):
        event_name = self.window.event_name_input.text().strip()

        if not event_name:
            QtWidgets.QMessageBox.warning(self.window, "Ошибка", "Введите название события!")
            return

        selected_date = self.window.calendar_widget.selectedDate()
        selected_time = self.window.time_edit.time()
        event_datetime = QDateTime(selected_date, selected_time)

        self.events.append({
            'name': event_name,
            'datetime': event_datetime
        })
        self.events.sort(key=lambda x: x['datetime'])
        self.update_events_list()
        self.window.event_name_input.clear()

    def update_events_list(self):
        self.window.events_list.clear()

        for event in self.events:
            event_datetime = event['datetime'].toString("dd.MM.yyyy HH:mm")
            event_text = f"{event_datetime} - {event['name']}"
            self.window.events_list.addItem(event_text)

    def clear_events(self):
        reply = QtWidgets.QMessageBox.question(
            self.window,
            "Подтверждение",
            "Вы уверены, что хотите очистить весь список событий?",
            QtWidgets.QMessageBox.Yes | QtWidgets.QMessageBox.No
        )

        if reply == QtWidgets.QMessageBox.Yes:
            self.events = []
            self.window.events_list.clear()

    def show(self):
        self.window.show()


def main():
    app = QtWidgets.QApplication(sys.argv)
    planner = DailyPlanner()
    planner.show()
    sys.exit(app.exec())


if __name__ == '__main__':
    main()