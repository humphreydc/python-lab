# Problem 2: Student Gradebook & Standing Evaluator
# Louise Delcastillo

# tuple ng mga quiz
MGA_QUIZ = ("Quiz 1", "Quiz 2", "Quiz 3")


def kunin_standing(average):
    if average >= 90:
        return "Dean's List (A)"
    elif average >= 85:
        return "Very Good (B)"
    elif average >= 80:
        return "Good (C)"
    elif average >= 75:
        return "Passed (D)"
    else:
        return "Needs Remedial (F)"


class Student:
    def __init__(self, pangalan_louise):
        self.pangalan_louise = pangalan_louise
        self.scores_delcastillo = []

    def dagdag_score(self, score):
        self.scores_delcastillo.append(score)

    def average(self):
        total = 0
        for score in self.scores_delcastillo:
            total += score
        return total / len(self.scores_delcastillo)

    def pasado(self):
        if self.average() >= 75:
            return True
        else:
            return False


def main():
    bilang = int(input("Enter number of students: "))
    mga_student_louise = []   # list ng Student

    for i in range(1, bilang + 1):
        pangalan = input(f"\nEnter name for student #{i}: ")
        student = Student(pangalan)

        for quiz in MGA_QUIZ:
            score = float(input(f"  Enter {quiz} score (0-100): "))
            # ulit pag hindi 0-100
            while score < 0 or score > 100:
                print("  Score must be between 0 and 100.")
                score = float(input(f"  Enter {quiz} score (0-100): "))
            student.dagdag_score(score)

        mga_student_louise.append(student)

    print("\n--- Class Standing Summary ---")
    for student in mga_student_louise:
        avg = student.average()
        print(f"{student.pangalan_louise}: Avg = {avg:.2f} | {kunin_standing(avg)}")

    print("\n--- Passed ---")
    for student in mga_student_louise:
        if student.pasado():
            print(f"{student.pangalan_louise} ({student.average():.2f})")

    print("\n--- Failed ---")
    for student in mga_student_louise:
        if not student.pasado():
            print(f"{student.pangalan_louise} ({student.average():.2f})")


if __name__ == "__main__":
    main()