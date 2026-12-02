from Class import SchoolClass
from student import Student
classes = {
    "5А": SchoolClass("5А"),
    "5Б": SchoolClass("5Б"),
}

classes["5А"].students = [
    Student("Иванов", [4, 5, 4]),
    Student("Петрова", [5, 5, 5]),
]
classes["5Б"].students = [
    Student("Козлов", [3, 4, 4]),
]


while True:
    print("\n1. Ученики класса")
    print("2. Средний балл класса")
    print("0. Выход")

    choice = input("Выберите 1, 2, 0: ")

    if choice == "1":
        c = input("Класс: ")
        if c in classes:
            classes[c].get_students()
        else:
            print("Нет такого класса")

    elif choice == "2":
        c = input("Класс: ")
        if c in classes:
            classes[c].get_avg_all()
        else:
            print("Нет такого класса")

    elif choice == "0":
        break