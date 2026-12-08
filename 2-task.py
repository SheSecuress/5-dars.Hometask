import sys
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QLineEdit, QPushButton, QVBoxLayout
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont

app = QApplication(sys.argv)

oyna = QWidget()
oyna.setWindowTitle("Juft sonlarni chiqarish")
oyna.resize(380, 400)

layout = QVBoxLayout()

juft = QLineEdit(oyna)
juft.setPlaceholderText("Sonlarni kiriting:")
layout.addWidget(juft)

button = QPushButton("Juft sonlarni chiqar", oyna)
layout.addWidget(button)

def juft_num():
    text = juft.text().strip()

    if not text:
        label.setText("Faqat sonlarni kiriting")
        return 

    num = text.split()
    juft_son = []

    for n in num:
        if n.lstrip("-").isdigit():
            son = int(n)
            if son % 2 == 0:
                juft_son.append(str(son))
        else:
            label.setText(f"{n}- son kiriting")
            return 

    if juft_son:
        label.setText(" ".join(juft_son))
    else:
        label.setText("Juft sonlar berilmagan")

label = QLabel("")
label.setAlignment(Qt.AlignCenter)
label.setFont(QFont("Consolas", 14))
layout.addWidget(label)

button.clicked.connect(juft_num)
oyna.setLayout(layout)
oyna.show()
sys.exit(app.exec_())