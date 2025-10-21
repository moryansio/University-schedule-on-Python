from models.group import Group

class GroupManager:
    def __init__(self):
        self.groups = []

    def add_group(self, specialty, course, student_count):
        self.groups.append(Group(specialty, course, student_count))

    def remove_group(self, specialty_name, course):
        self.groups = [g for g in self.groups if not (g.specialty.name == specialty_name and g.course == course)]

    def edit_group(self, specialty_name, course, new_course, new_count):
        for g in self.groups:
            if g.specialty.name == specialty_name and g.course == course:
                g.course = new_course
                g.student_count = new_count

    def list_groups(self):
        return self.groups

    def get_by_specialty(self, specialty_name):
        return [g for g in self.groups if g.specialty.name == specialty_name]
