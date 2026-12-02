class Student:
    def __init__(self, name: str, marks: list[int] = None, student_class: str = ""):
        self.name = name
        self.marks = marks if marks is not None else []
        self.student_class = student_class

    def __repr__(self):
        return self.name
    def avg(self) -> float:
        """Возвращает средний балл студента."""
        if not self.marks:
            return 0.0
        return sum(self.marks) / len(self.marks)

    def get_marks(self) -> list[int]:
        """Возвращает список оценок."""
        return self.marks


if __name__ == "__main__":
    student = ("Иван", [5, 4, 5, 3], "10А")
    print(f"Оценки: {student.get_marks()}")
    print(f"Средний балл: {student.avg():.2f}")



