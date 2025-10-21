from models.specialty import Specialty

class SpecialtyManager:
    def __init__(self):
        self.specialties = []

    def add_specialty(self, faculty, name, education_type):
        self.specialties.append(Specialty(faculty, name, education_type))

    def remove_specialty(self, name):
        self.specialties = [s for s in self.specialties if s.name != name]

    def edit_specialty(self, old_name, new_name, new_education_type):
        for s in self.specialties:
            if s.name == old_name:
                s.name = new_name
                s.education_type = new_education_type

    def list_specialties(self):
        return self.specialties

    def get_by_faculty(self, faculty_name):
        return [s for s in self.specialties if s.faculty.name == faculty_name]
