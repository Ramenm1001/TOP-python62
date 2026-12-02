class SchoolClass:
    def __init__(self, class_name):
        self.class_name = class_name
        self.students = []

    def get_avg_all(self):
        print("Седние баллы всех студентов:")
        for i in self.students:
            print(f"{i}: {i.avg()}")

    def get_students(self):
        print("Список учеников:")
        for i in self.students:
            print(i)