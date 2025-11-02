from opcode import HAVE_ARGUMENT


class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}

    def rate_lecture(self, lecturer, course, grade):
        if not isinstance(lecturer, Lecturer):
            return 'Ошибка'

        if course in self.courses_in_progress and course in lecturer.courses_attached:
            if course in lecturer.grades:
                lecturer.grades[course] += [grade]
            else:
                lecturer.grades[course] = [grade]
            return None
        else:
            return 'Ошибка'

    def average_grade(self):
        # Средняя оценка за домашние задания
        all_grades = [grade for grades in self.grades.values() for grade in grades]
        return sum(all_grades) / len(all_grades) if all_grades else 0

    def __str__(self):
        avg = self.average_grade()
        return (f'Имя:{self.name}\n'
                f'Фамилия:{self.surname}\n'
                f'Средняя оценка за домашнее задание:{avg:.1f}\n'
                f'Курсы в процессе изучения:{", ".join(self.courses_in_progress)}\n'
                f'Завершенные курсы:{", ".join(self.finished_courses)}')

    def __eq__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.average_grade() == other.average_grade()

    def __lt__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.average_grade() < other.average_grade()

    def __le__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.average_grade() <= other.average_grade()

    def __gt__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.average_grade() > other.average_grade()

    def __ge__(self, other):
        if not isinstance(other, Student):
            return NotImplemented
        return self.average_grade() >= other.average_grade()


class Mentor:
    def __init__(self, name, surname):
        self.courses_attached = []
        self.name = name
        self.surname = surname


class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}

    def average_grade(self):
        # Средняя оценка за все лекции
        all_grades = [grade for grades in self.grades.values() for grade in grades]
        return sum(all_grades) / len(all_grades) if all_grades else 0

    def __str__(self):
        avg = self.average_grade()
        return (f'Имя:{self.name}\n'
                f'Фамилия:{self.surname}\n'
                f'Средняя оценка за лекции:{avg:.1f}\n')

    def __eq__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.average_grade() == other.average_grade()

    def __lt__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.average_grade() < other.average_grade()

    def __le__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.average_grade() <= other.average_grade()

    def __gt__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.average_grade() > other.average_grade()

    def __ge__(self, other):
        if not isinstance(other, Lecturer):
            return NotImplemented
        return self.average_grade() >= other.average_grade()

class Reviewer(Mentor):

    def rate_hw(self, student, course, grade):
        if isinstance(student, Student) and course in self.courses_attached and course in student.courses_in_progress:
            if course in student.grades:
                student.grades[course] += [grade]
            else:
                student.grades[course] = [grade]
        else:
            return 'Ошибка'
    def __str__(self):
        return (f'Имя:{self.name}\n'
                f'Фамилия:{self.surname}\n')

"""
Подсчет средней оценки за домашние задания по всем студентам
в рамках конкретного курса.
"""
def average_hw_grade(student_list, course_name):

    total_sum = 0
    count = 0
    for student in student_list:
        if course_name in student.grades:
            course_grades = student.grades[course_name]
            total_sum += sum(course_grades)
            count += len(course_grades)

    if count == 0:
        return f'По курсу "{course_name}" оценок нет.'
    return total_sum / count

"""
Подсчет средней оценки за лекции всех лекторов
в рамках конкретного курса.
"""

def average_lecture_grade(lecturer_list, course_name):

    total_sum = 0
    count = 0
    for lecturer in lecturer_list:
        if course_name in lecturer.grades:
            course_grades = lecturer.grades[course_name]
            total_sum += sum(course_grades)
            count += len(course_grades)

    if count == 0:
        return f'По курсу "{course_name}" оценок нет.'
    return total_sum / count



best_student = Student('Ruoy', 'Eman', 'your_gender')
best_student.courses_in_progress += ['Python']

cool_mentor = Mentor('Some', 'Buddy')
cool_mentor.courses_attached += ['Python']

print(best_student.grades)

lecturer = Lecturer('Иван', 'Иванов')
reviewer = Reviewer('Пётр', 'Петров')
print(isinstance(lecturer, Mentor)) # True
print(isinstance(reviewer, Mentor)) # True
print(lecturer.courses_attached)    # []
print(reviewer.courses_attached)    # []

lecturer = Lecturer('Иван', 'Иванов')
lecturer1 = Lecturer('Арсений', 'Гонцов')
lecturer2 = Lecturer('Николай', 'Купцов')
lecturers = [lecturer, lecturer1, lecturer2]

reviewer = Reviewer('Пётр', 'Петров')
reviewer1 = Reviewer('Саша', 'Черный')
reviewer2 = Reviewer('Даша', 'Белая')
reviewers = [reviewer, reviewer1, reviewer2]

student = Student('Ольга', 'Алёхина', 'Ж')
student1 = Student('Сергей', 'Белый', 'М')
student2 = Student('Вася', 'Козлов', 'М')
students = [student, student1, student2]

student.courses_in_progress += ['Python', 'Java']
student1.courses_in_progress += ['Python', 'C++']
student2.courses_in_progress += ['C++', 'Java']
student.finished_courses += ['Python']
student1.finished_courses += ['C++']
student2.finished_courses += ['Java']

lecturer.courses_attached += ['Python', 'C++']
lecturer1.courses_attached += ['Python', 'Java']
lecturer2.courses_attached += ['Java', 'C++']

reviewer.courses_attached += ['Python', 'C++']
reviewer1.courses_attached += ['Python', 'Java']
reviewer2.courses_attached += ['Java', 'C++']

print(student.rate_lecture(lecturer, 'Python', 7))  # None
print(student.rate_lecture(lecturer, 'Java', 8))  # Ошибка
print(student.rate_lecture(lecturer, 'С++', 8))  # Ошибка
print(student.rate_lecture(reviewer, 'Python', 6))  # Ошибка

print(lecturer.grades)

print(reviewer)
print(lecturer)
print(student)

# 2. Вызываем все созданные методы

# Проверяющие выставляют оценки студентам
reviewer.rate_hw(student, 'Python', 9)
reviewer.rate_hw(student, 'Python', 10)
reviewer.rate_hw(student1, 'Python', 8)
reviewer.rate_hw(student1, 'C++', 7)

reviewer1.rate_hw(student, 'Python', 7)
reviewer1.rate_hw(student, 'Java', 10)
reviewer1.rate_hw(student1, 'Python', 9)

reviewer2.rate_hw(student, 'C++', 9)
reviewer2.rate_hw(student, 'Java', 8)
reviewer2.rate_hw(student1, 'C++', 9)

# Студенты выставляют оценки лекторам
student.rate_lecture(lecturer, 'Python', 9)
student.rate_lecture(lecturer1, 'Python', 10)
student.rate_lecture(lecturer1, 'Java', 8)

student1.rate_lecture(lecturer, 'Python', 7)
student1.rate_lecture(lecturer, 'C++', 10)
student1.rate_lecture(lecturer1, 'Python', 9)

student2.rate_lecture(lecturer, 'Java', 8)
student2.rate_lecture(lecturer, 'C++', 9)
student2.rate_lecture(lecturer1, 'Python', 9)

# Выводим информацию
print("--- Студенты ---")
print(student)
print("-----------------")
print(student1)
print("-----------------")
print(student2)
print("\n")

print("--- Лекторы ---")
print(lecturer)
print("-----------------")
print(lecturer1)
print("-----------------")
print(lecturer2)
print("\n")

print("--- Проверяющие ---")
print(reviewer)
print("-----------------")
print(reviewer1)
print("-----------------")
print(reviewer2)
print("\n")

print("--- Сравнение студентов ---")

print(f'Средняя Ольги: {student.average_grade():.1f}')
print(f'Средняя Сергея: {student1.average_grade():.1f}')
print(f'Ольга > Сергей: {student > student1}')
print(f'Ольга < Сергей: {student < student1}')
print(f'Ольга == Сергей: {student == student1}')
print(f'Ольга != Cергей: {student != student1}')
print("\n")

print("--- Сравнение лекторов ---")

print(f'Средняя Иванова: {lecturer.average_grade():.1f}')
print(f'Средняя Гонцова: {lecturer1.average_grade():.1f}')
print(f'Иванов > Гонцов: {lecturer > lecturer1}')
print(f'Иванов < Гонцов: {lecturer < lecturer1}')
print(f'Иванов >= Гонцов: {lecturer >= lecturer1}')
print(f'Иванов <= Гонцов: {lecturer <= lecturer1}')
print("\n")

print("--- Средние оценки по курсам ---")

# Считаем среднюю оценку по ДЗ
print(f"Средняя оценка за ДЗ по 'Python': {average_hw_grade(students, 'Python'):.1f}")
print(f"Средняя оценка за ДЗ по 'Java': {average_hw_grade(students, 'Java'):.1f}")
print(f"Средняя оценка за ДЗ по 'C++': {average_hw_grade(students, 'C++'):.1f}")
print("\n")

# Считаем среднюю оценку по лекциям
print(f"Средняя оценка за лекции по 'Python': {average_lecture_grade(lecturers, 'Python'):.1f}")
print(f"Средняя оценка за лекции по 'Java': {average_lecture_grade(lecturers, 'Java'):.1f}")
print(f"Средняя оценка за лекции по 'C++': {average_lecture_grade(lecturers, 'C++'):.1f}")