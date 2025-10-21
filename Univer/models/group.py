class Group:
    def __init__(self, specialty, course: int, student_count: int):
        self.specialty = specialty
        self.course = course
        self.student_count = student_count

    def __str__(self):
        return f"Group {self.specialty.name}, course {self.course}, {self.student_count} Students"
