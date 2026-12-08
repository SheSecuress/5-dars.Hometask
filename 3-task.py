import sys
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QLineEdit, QPushButton, QVBoxLayout
from PyQt5.QtGui import QFont

app = QApplication(sys.argv)

oyna = QWidget()
oyna.setWindowTitle("Matn tahlil dasturi")
oyna.resize(500, 200)

layout = QVBoxLayout()

matn = QLineEdit(oyna)
matn.setPlaceholderText("Matn: ")
matn.setMinimumHeight(230)
layout.addWidget(matn)


label = QLabel("\nSo'zlar soni: 0\nHarflar soni: 0\nBelgilar soni: 0\n")
label.setFont(QFont("Arial", 14))
layout.addWidget(label)

button = QPushButton("Hisobla", oyna)
button.setMinimumHeight(50)
layout.addWidget(button)

def matn_num():
    text = matn.text().strip()

    word = len(text.split()) if text else 0
    aplha = sum(1 for i in text if i.isalpha())
    sign = len(text)

    label.setText(f"So'zlar soni: {word}\nHarflar soni: {aplha}\nBelgilar soni: {sign}")

button.clicked.connect(matn_num)
oyna.setLayout(layout)
oyna.show()
sys.exit(app.exec_())
