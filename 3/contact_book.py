import sys
from PySide6 import QtWidgets
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import QFile


class ContactBook:
    def __init__(self):
        ui_file = QFile("contact_book.ui")
        ui_file.open(QFile.ReadOnly)
        loader = QUiLoader()
        self.window = loader.load(ui_file)
        ui_file.close()

        self.window.add_button.clicked.connect(self.add_contact)
        self.window.clear_button.clicked.connect(self.clear_contacts)
        self.window.delete_button.clicked.connect(self.delete_contact)
        self.contacts = []

    def add_contact(self):
        name = self.window.name_input.text().strip()
        surname = self.window.surname_input.text().strip()
        phone = self.window.phone_input.text().strip()

        if not name or not surname or not phone:
            QtWidgets.QMessageBox.warning(self.window, "Ошибка", "Заполните все поля!")
            return

        if not self.is_valid_phone(phone):
            QtWidgets.QMessageBox.warning(self.window, "Ошибка", "Введите корректный номер телефона!")
            return

        contact = {
            'name': name,
            'surname': surname,
            'phone': phone
        }

        self.contacts.append(contact)
        self.update_contacts_list()
        self.window.name_input.clear()
        self.window.surname_input.clear()
        self.window.phone_input.clear()
        self.window.name_input.setFocus()

    def is_valid_phone(self, phone):
        digits = ''.join(filter(str.isdigit, phone))
        return len(digits) >= 10  # Минимум 10 цифр

    def update_contacts_list(self):
        self.window.contacts_list.clear()

        for contact in self.contacts:
            contact_text = f"{contact['name']} {contact['surname']} - {contact['phone']}"
            self.window.contacts_list.addItem(contact_text)

    def clear_contacts(self):
        if not self.contacts:
            return

        reply = QtWidgets.QMessageBox.question(
            self.window,
            "Подтверждение",
            "Вы уверены, что хотите очистить весь список контактов?",
            QtWidgets.QMessageBox.Yes | QtWidgets.QMessageBox.No
        )

        if reply == QtWidgets.QMessageBox.Yes:
            self.contacts = []
            self.window.contacts_list.clear()

    def delete_contact(self):
        selected_items = self.window.contacts_list.selectedItems()

        if not selected_items:
            QtWidgets.QMessageBox.warning(self.window, "Ошибка", "Выберите контакт для удаления!")
            return

        selected_text = selected_items[0].text()

        reply = QtWidgets.QMessageBox.question(
            self.window,
            "Подтверждение",
            f"Удалить контакт: {selected_text}?",
            QtWidgets.QMessageBox.Yes | QtWidgets.QMessageBox.No
        )

        if reply == QtWidgets.QMessageBox.Yes:
            for i, contact in enumerate(self.contacts):
                contact_display = f"{contact['name']} {contact['surname']} - {contact['phone']}"
                if contact_display == selected_text:
                    del self.contacts[i]
                    break

            self.update_contacts_list()

    def show(self):
        self.window.show()


def main():
    app = QtWidgets.QApplication(sys.argv)
    contact_book = ContactBook()
    contact_book.show()
    sys.exit(app.exec())


if __name__ == '__main__':
    main()