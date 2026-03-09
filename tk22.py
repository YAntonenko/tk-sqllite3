import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
import subprocess
import sys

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


def search_data():
    keyword = search_entry.get()

    for row in tree.get_children():
        tree.delete(row)

    cursor.execute(
        "SELECT id, title, description, teacher_id FROM courses WHERE title LIKE ?",
        (f"%{keyword}%",)
    )

    rows = cursor.fetchall()

    for row in rows:
        tree.insert("", tk.END, values=row)


def select_row(event):
    global selected_id

    item = tree.focus()
    values = tree.item(item, "values")

    if values:
        selected_id = values[0]


def delete_row():
    global selected_id

    if selected_id is None:
        messagebox.showerror("Viga", "Vali rida tabelist")
        return

    try:
        cursor.execute("DELETE FROM courses WHERE id=?", (selected_id,))
        conn.commit()

        messagebox.showinfo("Info", "Kursus kustutatud!")
        load_data()

    except:
        messagebox.showerror("Error", "Kustutamine ebaõnnestus")


def open_add():
    subprocess.Popen([sys.executable, "tk19.py"])


def open_update():
    subprocess.Popen([sys.executable, "tk21.py"])


root = tk.Tk()
root.title("Kursused")
root.geometry("900x500")

top_frame = tk.Frame(root)
top_frame.pack(fill="x", pady=10)

tk.Label(top_frame, text="Otsi kursuse pealkirja järgi:").pack(side="left", padx=5)

search_entry = tk.Entry(top_frame, width=30)
search_entry.pack(side="left")

tk.Button(top_frame, text="Otsi", command=search_data).pack(side="left", padx=5)

tk.Button(top_frame, text="Lisa andmeid", command=open_add).pack(side="right", padx=5)
tk.Button(top_frame, text="Uuenda", command=open_update).pack(side="right", padx=5)
tk.Button(top_frame, text="Kustuta", command=delete_row).pack(side="right", padx=5)

columns = ("id","title","description","teacher_id")

tree = ttk.Treeview(root, columns=columns, show="headings")

tree.heading("id", text="ID")
tree.heading("title", text="Title")
tree.heading("description", text="Description")
tree.heading("teacher_id", text="Teacher ID")

tree.column("id", width=50)
tree.column("title", width=200)
tree.column("description", width=450)
tree.column("teacher_id", width=100)

tree.pack(fill="both", expand=True)

tree.bind("<<TreeviewSelect>>", select_row)

load_data()

root.mainloop()
