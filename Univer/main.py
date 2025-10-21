import tkinter as tk
import db
from ui.main_ui import MainUI

if __name__ == "__main__":
    db.init_db()
    root = tk.Tk()
    app = MainUI(root)
    root.mainloop()



