class Student:
    def __init__(self, name, group, avg_grade):
        self.name = name
        self.group = group
        self.avg_grade = avg_grade

    def show_info(self):
        print(f"Student: {self.name} | Group: {self.group} | Average Grade: {self.avg_grade}")

s1 = Student("Oleg Bondar", "CS-101", 88.5)
s2 = Student("Anna Koval", "CS-101", 95.0)
s3 = Student("Ivan Tkach", "CS-102", 76.4)

s1.show_info()
s2.show_info()
s3.show_info()