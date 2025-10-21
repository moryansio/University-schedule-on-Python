class Subject:
    def __init__(self, specialty, name: str, form: str, hours: int, subject_type: str, teacher: str, room: str):
        self.specialty = specialty
        self.name = name
        self.form = form
        self.hours = hours
        self.subject_type = subject_type
        self.teacher = teacher
        self.room = room

    def __str__(self):
        return f"{self.name} ({self.subject_type}) - {self.teacher}, {self.room}"
