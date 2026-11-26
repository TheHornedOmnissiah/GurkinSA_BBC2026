from PyQt6.QtWidgets import QApplication, QWidget, QLabel, QLineEdit, QPushButton, QComboBox, QMessageBox, QGridLayout
import sqlite3


conn = sqlite3.connect("area.db")
cur = conn.cursor()
cur.execute('CREATE TABLE IF NOT EXISTS Vls (id INTEGER PRIMARY KEY, frst INTEGER NOT NULL, scnd INTEGER NOT NULL, type TEXT NOT NULL)')
cur.execute('CREATE TABLE IF NOT EXISTS Answrs (id INTEGER PRIMARY KEY, answ INTEGER NOT NULL, vlss INTEGER REFERENCES Vls(id))')
conn.commit()
conn.close()


def v():
    try:
        x = float(b.text())
        y = float(inp.text())
    except ValueError:
        QMessageBox.warning(w, "Сбой", "Только цифры!")
        return

    if x <= 0 or y <= 0:
        QMessageBox.warning(w, "Сбой", "Больше нуля!")
        return

    z = x * y if e.currentText() == "Прямоугольник" else 0.5 * x * y
    t = e.currentText()
    p = sqlite3.connect("area.db")
    k = p.cursor()
    k.execute('INSERT INTO Vls (frst, scnd, type) VALUES (?, ?, ?)', (x, y, t))
    i = k.lastrowid
    k.execute('INSERT INTO Answrs (answ, vlss) VALUES (?, ?)', (z, i))
    p.commit()
    p.close()
    g.setText(f"Итог: {z:.2f}")
    QMessageBox.information(w, "Ок", "Готово!")

m = QApplication([])
w = QWidget()

a = QLabel("A:")
b = QLineEdit()
c = QLabel("B:")
inp = QLineEdit()
e = QComboBox()
e.addItems(["Прямоугольник", "Треугольник"])
f = QPushButton("Счет")
g = QLabel("Итог: -")

h = QGridLayout()
h.addWidget(a, 0, 0)
h.addWidget(b, 0, 1)
h.addWidget(c, 1, 0)
h.addWidget(inp, 1, 1)
h.addWidget(e, 2, 0, 1, 2)
h.addWidget(f, 3, 0, 1, 2)
h.addWidget(g, 4, 0, 1, 2)

w.setLayout(h)
f.clicked.connect(v)
w.show()
m.exec()