import sys
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QLineEdit, QPushButton, QVBoxLayout
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont


app = QApplication(sys.argv)

oyna = QWidget()
oyna.setWindowTitle("Kvadrat chizish")
oyna.resize(380, 400)

layout = QVBoxLayout()

star = QLineEdit(oyna)
star.setPlaceholderText("Size: ")
layout.addWidget(star)

shower = QPushButton("Chizish", oyna)
layout.addWidget(shower)

def kvadrat():
    text = star.text().strip()

    if not text.isdigit():
        label.setText("Faqat raqam kiriting")
        return
    
    n = int(text)
    if n <= 0 or n > 9:
        label.setText("Faqat 1 dan 9 gacha raqam kiriting")
        return 
    
    yulduz = [" ".join(["*"] * n) for i in range(n)]
    label.setText("\n".join(yulduz))

label = QLabel("")
label.setAlignment(Qt.AlignCenter)
label.setFont(QFont("Consolas", 14))
layout.addWidget(label)


shower.clicked.connect(kvadrat)
oyna.setLayout(layout)
oyna.show()
sys.exit(app.exec_())