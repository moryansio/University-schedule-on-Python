class Specialty:
    def __init__(self, faculty, name: str, education_type: str):
        self.faculty = faculty
        self.name = name
        self.education_type = education_type

    def __str__(self):
        return f"{self.name} ({self.education_type}) - {self.faculty.name}"
