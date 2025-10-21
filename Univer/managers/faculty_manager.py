from models.faculty import Faculty

class FacultyManager:
    def __init__(self):
        self.faculties = []

    def add_faculty(self, name, research_area):
        self.faculties.append(Faculty(name, research_area))

    def remove_faculty(self, name):
        self.faculties = [f for f in self.faculties if f.name != name]

    def edit_faculty(self, old_name, new_name, new_area):
        for f in self.faculties:
            if f.name == old_name:
                f.name = new_name
                f.research_area = new_area

    def list_faculties(self):
        return self.faculties
