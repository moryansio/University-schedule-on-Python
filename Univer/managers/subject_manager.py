from models.subject import Subject

class SubjectManager:
    def __init__(self):
        self.subjects = []

    def add_subject(self, specialty, name, form, hours, subject_type, teacher, room):
        self.subjects.append(Subject(specialty, name, form, hours, subject_type, teacher, room))

    def remove_subject(self, name):
        self.subjects = [s for s in self.subjects if s.name != name]

    def edit_subject(self, old_name, new_name, new_form, new_hours, new_type, new_teacher, new_room):
        for s in self.subjects:
            if s.name == old_name:
                s.name = new_name
                s.form = new_form
                s.hours = new_hours
                s.subject_type = new_type
                s.teacher = new_teacher
                s.room = new_room

    def list_subjects(self):
        return self.subjects

    def get_by_specialty(self, specialty_name):
        return [s for s in self.subjects if s.specialty.name == specialty_name]
