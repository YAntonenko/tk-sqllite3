import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
import subprocess
import sys

DB_NAME = "yantonenko.db"

def load_data():
    for row in tree.get_children():
        tree.delete(row)

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT id, title, description, teacher_id FROM courses")
    rows = cursor.fetchall()
    conn.close()

    for row in rows:
        tree.insert("", tk.END, values=row)

def search_data():
    keyword = search_entry.get().strip()

    for row in tree.get_children():
        tree.delete(row)

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute(
        "SELECT id, title, description, teacher_id FROM courses WHERE title LIKE ?",
        (f"%{keyword}%",)
    )
    rows = cursor.fetchall()
    conn.close()

    for row in rows:
        tree.insert("", tk.END, values=row)

    if not rows:
        messagebox.showinfo("Info", "Andmeid ei leitud")

def open_tk19():
    try:
        subprocess.Popen([sys.executable, "tk19.py"])
    except:
        messagebox.showerror("Viga", "tk19.py ei avanenud")

root = tk.Tk()
root.title("Courses database")
root.geometry("700x400")

top_frame = tk.Frame(root)
top_frame.pack(pady=10)

tk.Label(top_frame, text="Otsi title järgi:").pack(side="left", padx=5)

search_entry = tk.Entry(top_frame, width=25)
search_entry.pack(side="left", padx=5)

tk.Button(top_frame, text="Otsi", command=search_data).pack(side="left", padx=5)
tk.Button(top_frame, text="Näita kõiki", command=load_data).pack(side="left", padx=5)
tk.Button(top_frame, text="Lisa andmeid", command=open_tk19).pack(side="left", padx=5)

frame = tk.Frame(root)
frame.pack(fill="both", expand=True, padx=10, pady=10)

columns = ("id", "title", "description", "teacher_id")

tree = ttk.Treeview(frame, columns=columns, show="headings")
tree.heading("id", text="ID")
tree.heading("title", text="Title")
tree.heading("description", text="Description")
tree.heading("teacher_id", text="Teacher ID")

tree.column("id", width=50)
tree.column("title", width=150)
tree.column("description", width=300)
tree.column("teacher_id", width=80)

scrollbar = ttk.Scrollbar(frame, orient="vertical", command=tree.yview)
tree.configure(yscrollcommand=scrollbar.set)

tree.pack(side="left", fill="both", expand=True)
scrollbar.pack(side="right", fill="y")

load_data()

root.mainloop()
