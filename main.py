from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import (QApplication, QWidget, QPushButton,
        QLabel, QVBoxLayout, QRadioButton, QHBoxLayout, QMessageBox, QGroupBox)
from random import shuffle

app = QApplication([])
win = QWidget()
win.setWindowTitle('Memory Card')
main_layout = QVBoxLayout()

question = QLabel('Какой национальности не существует?')
question1 = QGroupBox('варианты ответов')
sweanr = QPushButton('Ответить')
answer1 = QRadioButton('Энцы')
answer2 = QRadioButton('Смурфы')
answer3 = QRadioButton('Чулымцы')
answer4 = QRadioButton('Алеуты')
buttonH1 = QHBoxLayout()
buttonH2 = QVBoxLayout()
buttonH3 = QVBoxLayout()
buttonH3.addWidget(answer1)
buttonH3.addWidget(answer2)
buttonH2.addWidget(answer3)
buttonH2.addWidget(answer4)
buttonH1.addLayout(buttonH2)
buttonH1.addLayout(buttonH3)
question1.setLayout(buttonH1)

RadioGroup = QGroupBox('результат теста')
show1 = QVBoxLayout()
show2 = QLabel('Правильно/Неправильно')
show3 = QLabel('Правильный ответ')
show1.addWidget(show2)
show1.addWidget(show3)
RadioGroup.setLayout(show1)

def show_qestions():
    question1.show()
    RadioGroup.hide()
    sweanr.setText('Ответить')
    question1.setExclusive(False)
    answer1.setChecked(False)
    answer2.setChecked(False)
    answer3.setChecked(False)
    answer4.setChecked(False)
    question1.setExclusive(True)

def show_resilt():
    question1.hide()
    RadioGroup.show()
    sweanr.setText('Следующий вопрос')

answers = [answer1, answer2, answer3, answer4]
shuffle(answers)

def ask(ask, right_answer, worng1, worng2, worng3):
    answers[0].setText(right_answer)
    answers[1].setText(worng1)
    answers[2].setText(worng2)
    answers[3].setText(worng3)
    question.setText(ask)
    show3.setText(right_answer)
    show_qestions()

def check_answer():
    if answers[0].isChecked():
        show_correct('Правильно!')
    else:
        if answers[1].isChecked() or answers[2].isChecked() or answers[3].isChecked():
            show_correct('Неправильно!')

def show_correct(res):
    show2.setText(res)
    show_resilt()

question1.show()
RadioGroup.hide()

main_layout.addWidget(question)
main_layout.addWidget(RadioGroup)
main_layout.addWidget(question1)
main_layout.addWidget(sweanr)

ask('В каком году был основан СССР?', '1922', '1901', '1927', '1897')
sweanr.clicked.connect(check_answer)

win.setLayout(main_layout)
win.show()
app.exec_()
