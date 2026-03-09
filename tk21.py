import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3

conn = sqlite3.connect("yantonenko.db")
cursor = conn.cursor()

selected_id = None

def load_data():
    for row in tree.get_children():
        tree.delete(row)

    cursor.execute("SELECT id, title, description, teacher_id FROM courses")
    rows = cursor.fetchall()

    for row in rows:
        tree.insert("", tk.END, values=row)





def select_row(event):
    global selected_id

    item = tree.focus()
    values = tree.item(item, "values")

    if values:
        selected_id = values[0]

        title_entry.delete(0, tk.END)
        title_entry.insert(0, values[1])

        desc_entry.delete(0, tk.END)
        desc_entry.insert(0, values[2])

        teacher_entry.delete(0, tk.END)
        teacher_entry.insert(0, values[3])

def update_data():
    global selected_id

    title = title_entry.get()
    description = desc_entry.get()
    teacher = teacher_entry.get()

    try:
        cursor.execute("""
        UPDATE courses
        SET title=?, description=?, teacher_id=?
        WHERE id=?
        """, (title, description, teacher, selected_id))

        conn.commit()

        messagebox.showinfo("Info", "Andmed uuendatud!")
        load_data()

    except:
        messagebox.showerror("Error", "Uuendamine ebaõnnestus")

root = tk.Tk()
root.title("Courses update")
root.geometry("700x400")

tree = ttk.Treeview(root, columns=("id","title","description","teacher"), show="headings")

tree.heading("id", text="ID")
tree.heading("title", text="Title")
tree.heading("description", text="Description")
tree.heading("teacher", text="Teacher ID")

tree.pack(fill="both", expand=True)

tree.bind("<<TreeviewSelect>>", select_row)

frame = tk.Frame(root)
frame.pack(pady=10)

tk.Label(frame, text="Title").grid(row=0,column=0)
title_entry = tk.Entry(frame)
title_entry.grid(row=0,column=1)

tk.Label(frame, text="Description").grid(row=1,column=0)
desc_entry = tk.Entry(frame)
desc_entry.grid(row=1,column=1)

tk.Label(frame, text="Teacher ID").grid(row=2,column=0)
teacher_entry = tk.Entry(frame)
teacher_entry.grid(row=2,column=1)

tk.Button(frame, text="Uuenda", command=update_data).grid(row=3,column=0,columnspan=2,pady=10)

load_data()






root.mainloop()
