import sys
from PyQt6.QtWidgets import (
    QApplication,
    QTableWidgetItem,
    QVBoxLayout,
    QHBoxLayout,
    QWidget,
    QLabel,
    QSpinBox,
    QPushButton,
    QTableWidget,
    QMessageBox,
    QLineEdit
)

class App(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Ratings App")
        self.resize(550, 400)

        layout = QVBoxLayout()

        self.input_item = QLineEdit()
        self.input_item.setPlaceholderText("Введите название предмета")

        self.input_rating = QSpinBox()
        self.input_rating.setRange(1, 5)
        self.input_rating.setPrefix("Оценка: ")

        self.add_btn = QPushButton("Добавить оценку")

        self.table = QTableWidget()
        self.table.setColumnCount(2)
        self.table.setHorizontalHeaderLabels(["Предмет", "Оценка"])
        self.table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)

        self.delete_btn = QPushButton("Удалить запись")
        self.calculate_btn = QPushButton("Рассчитать среднюю балл")
        self.result_label = QLabel("Средний балл: N/A")

        layout.addWidget(self.input_item)
        layout.addWidget(self.input_rating)
        layout.addWidget(self.add_btn)
        layout.addWidget(self.table)
        layout.addWidget(self.delete_btn)
        layout.addWidget(self.calculate_btn)
        layout.addWidget(self.result_label)

        self.setLayout(layout)

        self.add_btn.clicked.connect(self.add_rating)
        self.delete_btn.clicked.connect(self.delete_rating)
        self.calculate_btn.clicked.connect(self.calculate_average)

    def add_rating(self):
        rating = self.input_rating.value()
        item = self.input_item.text().strip()
        if not item:
            QMessageBox.warning(self, "Ошибка", "Название предмета не может быть пустым.")
            return
        row_position = self.table.rowCount()
        self.table.insertRow(row_position)
        self.table.setItem(row_position, 0, QTableWidgetItem(item))
        self.table.setItem(row_position, 1, QTableWidgetItem(str(rating)))
        self.input_item.clear()
        self.input_rating.setValue(1)

    def delete_rating(self):
        selected_row = self.table.currentRow()
        if selected_row >= 0:
            self.table.removeRow(selected_row)
        else:
            QMessageBox.warning(self, "Ошибка", "Выберите запись для удаления.")

    def calculate_average(self):
        total = 0
        count = self.table.rowCount()

        if count == 0:
            QMessageBox.warning(self, "Нет записей для расчета.")
            return
        
        for row in range(count):
            rating_item = self.table.item(row, 1)
            if rating_item is not None:
                total += int(rating_item.text())
        average = total / count
        self.result_label.setText(f"Средний балл: {average:.2f}")
        return average

app = QApplication(sys.argv)
window = App()
window.show()
sys.exit(app.exec())