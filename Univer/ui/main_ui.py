import tkinter as tk
from tkinter import messagebox
import db

class MainUI:
    def __init__(self, root):
        self.root = root
        self.root.title("University: Schedule")
        self.conn = db.connect()

        self.entity = tk.StringVar(value="Faculty")
        self.menu = tk.OptionMenu(root, self.entity, "Faculty", "Speciality", "Group", "Discipline", command=self.refresh)
        self.menu.pack()

        self.listbox = tk.Listbox(root, width=80)
        self.listbox.pack()

        tk.Button(root, text="Add", command=self.add).pack()
        tk.Button(root, text="Delete", command=self.delete).pack()
        tk.Button(root, text="Edit", command=self.edit).pack()

        self.refresh()

    # Валидация
    def validate_education_type(self, value):
        return value in ["Bachelor's", "Master's", "Postgraduate"]

    def validate_form(self, value):
        return value in ["Full-time", "Part-time"]

    def validate_subject_type(self, value):
        return value in ["Lectures", "Practices", "Laboratory"]

    def validate_integer(self, value):
        return value.isdigit()

    # Диалог с проверкой
    def ask_valid_input(self, title, prompt, validator, initial=""):
        dialog = tk.Toplevel(self.root)
        dialog.title(title)
        dialog.grab_set()
        dialog.resizable(False, False)

        tk.Label(dialog, text=prompt).pack(padx=10, pady=5)
        entry = tk.Entry(dialog)
        entry.insert(0, initial)
        entry.pack(padx=10, pady=5)

        result = {"value": None}

        def on_ok():
            val = entry.get().strip()
            if validator(val):
                result["value"] = val
                dialog.destroy()
            else:
                messagebox.showerror("Error", "Incorrect input. Please try again.")

        def on_cancel():
            dialog.destroy()

        ok_btn = tk.Button(dialog, text="ОК", command=on_ok)
        ok_btn.pack(side="left", padx=10, pady=10)
        cancel_btn = tk.Button(dialog, text="Cancel", command=on_cancel)
        cancel_btn.pack(side="right", padx=10, pady=10)

        dialog.protocol("WM_DELETE_WINDOW", on_cancel)
        self.root.wait_window(dialog)
        return result["value"]

    def refresh(self, *_):
        self.listbox.delete(0, tk.END)
        cursor = self.conn.cursor()
        entity = self.entity.get()

        if entity == "Faculty":
            cursor.execute("SELECT id, name, research_area FROM faculty")
            self.items = cursor.fetchall()
            for f in self.items:
                self.listbox.insert(tk.END, f"{f[1]} ({f[2]})")

        elif entity == "Speciality":
            cursor.execute("""SELECT specialty.id, specialty.name, specialty.education_type, faculty.name 
                              FROM specialty JOIN faculty ON specialty.faculty_id = faculty.id""")
            self.items = cursor.fetchall()
            for s in self.items:
                self.listbox.insert(tk.END, f"{s[1]} ({s[2]}) — {s[3]}")

        elif entity == "Group":
            cursor.execute("""SELECT student_group.id, specialty.name, student_group.course, student_group.student_count 
                              FROM student_group JOIN specialty ON student_group.specialty_id = specialty.id""")
            self.items = cursor.fetchall()
            for g in self.items:
                self.listbox.insert(tk.END, f"{g[1]}, Curse {g[2]}, Students: {g[3]}")

        elif entity == "Discipline":
            cursor.execute("""SELECT subject.id, subject.name, subject.type, subject.form, subject.hours, 
                                     subject.teacher, subject.room, specialty.name 
                              FROM subject JOIN specialty ON subject.specialty_id = specialty.id""")
            self.items = cursor.fetchall()
            for s in self.items:
                self.listbox.insert(tk.END, f"{s[1]} ({s[2]}, {s[3]}) — {s[4]} ч., {s[5]}, {s[6]} [{s[7]}]")

    def add(self):
        cursor = self.conn.cursor()
        entity = self.entity.get()

        if entity == "Faculty":
            name = self.ask_valid_input("Name", "Enter the name of the faculty:", lambda v: bool(v))
            if name is None: return
            area = self.ask_valid_input("Direction", "Enter scientific direction:", lambda v: bool(v))
            if area is None: return
            cursor.execute("INSERT INTO faculty (name, research_area) VALUES (?, ?)", (name, area))

        elif entity == "Speciality":
            faculties = cursor.execute("SELECT id, name FROM faculty").fetchall()
            if not faculties:
                messagebox.showerror("Error", "First add faculty.")
                return
            names = [f[1] for f in faculties]
            selected = self.ask_valid_input("Faculty", f"Select faculty:\n{', '.join(names)}", lambda v: v in names)
            if selected is None: return
            faculty = next((f for f in faculties if f[1] == selected), None)
            name = self.ask_valid_input("Name", "Enter the name of the specialty:", lambda v: bool(v))
            if name is None: return
            edu = self.ask_valid_input("Type of education", "Bachelor's, Master's, Postgraduate:", self.validate_education_type)
            if edu is None: return
            cursor.execute("INSERT INTO specialty (faculty_id, name, education_type) VALUES (?, ?, ?)",
                           (faculty[0], name, edu))

        elif entity == "Group":
            specs = cursor.execute("SELECT id, name FROM specialty").fetchall()
            if not specs:
                messagebox.showerror("Error", "Add a specialty first.")
                return
            names = [s[1] for s in specs]
            selected = self.ask_valid_input("Speciality", f"Choose a specialty:\n{', '.join(names)}", lambda v: v in names)
            if selected is None: return
            spec = next((s for s in specs if s[1] == selected), None)
            course = self.ask_valid_input("Curse", "Enter Curse:", self.validate_integer)
            if course is None: return
            count = self.ask_valid_input("Students", "Number of students:", self.validate_integer)
            if count is None: return
            cursor.execute("INSERT INTO student_group (specialty_id, course, student_count) VALUES (?, ?, ?)",
                           (spec[0], int(course), int(count)))

        elif entity == "Discipline":
            specs = cursor.execute("SELECT id, name FROM specialty").fetchall()
            if not specs:
                messagebox.showerror("Error", "Add a specialty first.")
                return
            names = [s[1] for s in specs]
            selected = self.ask_valid_input("Speciality", f"Choose a specialty:\n{', '.join(names)}", lambda v: v in names)
            if selected is None: return
            spec = next((s for s in specs if s[1] == selected), None)
            name = self.ask_valid_input("Name", "Name of discipline:", lambda v: bool(v))
            if name is None: return
            form = self.ask_valid_input("Form", "Form of study (Full-time/Part-time):", self.validate_form)
            if form is None: return
            hours = self.ask_valid_input("Hours", "Number of hours:", self.validate_integer)
            if hours is None: return
            typ = self.ask_valid_input("Type", "Type of lesson (Lectures, Workshops, Labs):", self.validate_subject_type)
            if typ is None: return
            teacher = self.ask_valid_input("Teacher", "Full name of the teacher:", lambda v: bool(v))
            if teacher is None: return
            room = self.ask_valid_input("Audience", "Audience number:", lambda v: bool(v))
            if room is None: return
            cursor.execute("""INSERT INTO subject 
                (specialty_id, name, form, hours, type, teacher, room) 
                VALUES (?, ?, ?, ?, ?, ?, ?)""",
                (spec[0], name, form, int(hours), typ, teacher, room))

        self.conn.commit()
        self.refresh()

    def delete(self):
        idx = self.listbox.curselection()
        if not idx:
            return
        entity = self
        entity = self.entity.get()
        item_id = self.items[idx[0]][0]

        table_map = {
            "Faculty": "faculty",
            "Speciality": "specialty",
            "Group": "student_group",
            "Discipline": "subject"
        }

        table = table_map.get(entity)
        if not table:
            return

        confirm = messagebox.askyesno("Confirmation", f"Remove the selected item from {entity}?")
        if confirm:
            self.conn.execute(f"DELETE FROM {table} WHERE id = ?", (item_id,))
            self.conn.commit()
            self.refresh()

    def edit(self):
        idx = self.listbox.curselection()
        if not idx:
            return

        entity = self.entity.get()
        item = self.items[idx[0]]
        cursor = self.conn.cursor()

        if entity == "Faculty":
            new_name = self.ask_valid_input("New name", "Enter a new faculty name:", lambda v: bool(v),
                                            initial=item[1])
            if new_name is None: return
            new_area = self.ask_valid_input("New direction", "Enter a new direction:", lambda v: bool(v),
                                            initial=item[2])
            if new_area is None: return
            cursor.execute("UPDATE faculty SET name = ?, research_area = ? WHERE id = ?", (new_name, new_area, item[0]))

        elif entity == "Speciality":
            new_name = self.ask_valid_input("New name", "Enter a new specialty name:",
                                            lambda v: bool(v), initial=item[1])
            if new_name is None: return
            new_type = self.ask_valid_input("New type of education", "Bachelor's, Master's, Postgraduate:",
                                            self.validate_education_type, initial=item[2])
            if new_type is None: return
            cursor.execute("UPDATE specialty SET name = ?, education_type = ? WHERE id = ?",
                           (new_name, new_type, item[0]))

        elif entity == "Group":
            new_course = self.ask_valid_input("New course", "Enter course:", self.validate_integer,
                                              initial=str(item[2]))
            if new_course is None: return
            new_count = self.ask_valid_input("New number of students", "Enter number:", self.validate_integer,
                                             initial=str(item[3]))
            if new_count is None: return
            cursor.execute("UPDATE student_group SET course = ?, student_count = ? WHERE id = ?",
                           (int(new_course), int(new_count), item[0]))

        elif entity == "Discipline":
            new_name = self.ask_valid_input("New name", "Name of discipline:", lambda v: bool(v),
                                            initial=item[1])
            if new_name is None: return
            new_type = self.ask_valid_input("New type", "Type of lesson (Lectures, Workshops, Labs):",
                                            self.validate_subject_type, initial=item[2])
            if new_type is None: return
            new_form = self.ask_valid_input("New form", "Form of study (Full-time/Part-time):", self.validate_form,
                                            initial=item[3])
            if new_form is None: return
            new_hours = self.ask_valid_input("New hours", "Number of hours:", self.validate_integer,
                                             initial=str(item[4]))
            if new_hours is None: return
            new_teacher = self.ask_valid_input("New teacher", "Full name:", lambda v: bool(v), initial=item[5])
            if new_teacher is None: return
            new_room = self.ask_valid_input("New audience", "Number:", lambda v: bool(v), initial=item[6])
            if new_room is None: return
            cursor.execute("""UPDATE subject SET name = ?, type = ?, form = ?, hours = ?, teacher = ?, room = ? 
                                  WHERE id = ?""",
                           (new_name, new_type, new_form, int(new_hours), new_teacher, new_room, item[0]))

        self.conn.commit()
        self.refresh()
