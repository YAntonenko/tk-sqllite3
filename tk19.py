import tkinter as tk
from tkinter import messagebox
import sqlite3

conn = sqlite3.connect("yantonenko.db")
cursor = conn.cursor()



def clear_entries():
    for entry in entries.values():
        entry.delete(0, tk.END)





def add_course():
    title = entries["title"].get().strip()
    description = entries["description"].get().strip()
    teacher_id = entries["teacher_id"].get().strip()

    if not title or not description or not teacher_id:
        messagebox.showerror("Viga", "Kõik väljad on kohustuslikud!")
        return
    try:
        teacher_id = int(teacher_id)
        cursor.execute("""
            INSERT INTO courses (title, description, teacher_id)
            VALUES (?, ?, ?)
        """, (title, description, teacher_id))
        conn.commit()
        messagebox.showinfo("Edu", "Kursus lisati edukalt!")
        clear_entries()
    except ValueError:
        messagebox.showerror("Viga", "Teacher ID peab olema number!")
    except Exception as e:
        messagebox.showerror("Viga", f"Lisamine ebaõnnestus!\n{e}")



root = tk.Tk()
root.title("Courses database")
root.geometry("400x250")



entries = {}

fields = [
    ("Title", "title"),
    ("Description", "description"),
    ("Teacher ID", "teacher_id")
]

for i, (label_text, field_name) in enumerate(fields):
    tk.Label(root, text=label_text).grid(row=i, column=0, padx=10, pady=10, sticky="w")
    entry = tk.Entry(root, width=30)
    entry.grid(row=i, column=1, padx=10, pady=10)
    entries[field_name] = entry

tk.Button(root, text="Lisa", command=add_course).grid(row=4, column=0, padx=10, pady=20)
tk.Button(root, text="Puhasta", command=clear_entries).grid(row=4, column=1, padx=10, pady=20)

root.mainloop()