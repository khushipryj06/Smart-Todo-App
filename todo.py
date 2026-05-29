import tkinter as tk
from tkinter import messagebox
import sqlite3

# ----------------- 1. DATABASE LOGIC -----------------

def init_db():
    conn = sqlite3.connect("todo.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            task_text TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()

def load_tasks():
    task_listbox.delete(0, tk.END)
    conn = sqlite3.connect("todo.db")
    cursor = conn.cursor()
    cursor.execute("SELECT task_text FROM tasks")
    rows = cursor.fetchall()
    for row in rows:
        task_listbox.insert(tk.END, f"Task: {row[0]}")
    conn.close()

def add_task():
    task = task_entry.get()
    if task.strip() != "":
        conn = sqlite3.connect("todo.db")
        cursor = conn.cursor()
        cursor.execute("INSERT INTO tasks (task_text) VALUES (?)", (task,))
        conn.commit()
        conn.close()
        
        task_entry.delete(0, tk.END)
        load_tasks()
    else:
        messagebox.showwarning("Warning", "Please enter a task!")

def delete_task():
    try:
        selected_task_index = task_listbox.curselection()[0]
        selected_task_text = task_listbox.get(selected_task_index).replace("Task: ", "")
        
        conn = sqlite3.connect("todo.db")
        cursor = conn.cursor()
        cursor.execute("DELETE FROM tasks WHERE task_text = ?", (selected_task_text,))
        conn.commit()
        conn.close()
        
        load_tasks()
    except IndexError:
        messagebox.showwarning("Warning", "Please select a task to delete!")

def clear_all():
    if messagebox.askyesno("Confirm", "Do you want to delete all tasks?"):
        conn = sqlite3.connect("todo.db")
        cursor = conn.cursor()
        cursor.execute("DELETE FROM tasks")
        conn.commit()
        conn.close()
        
        load_tasks()

# ----------------- 2. UI DESIGN -----------------

init_db()

root = tk.Tk()
root.title("Advanced To-Do Application")
root.geometry("400x450")
root.config(bg="#f0f0f0")

title_label = tk.Label(root, text="To-Do List (with Database)", font=("Helvetica", 16, "bold"), bg="#f0f0f0", fg="#333333")
title_label.pack(pady=10)

task_entry = tk.Entry(root, font=("Helvetica", 14), width=24)
task_entry.pack(pady=10)

add_button = tk.Button(root, text="Add Task", font=("Helvetica", 12, "bold"), bg="#4CAF50", fg="white", width=15, command=add_task)
add_button.pack(pady=5)

frame = tk.Frame(root)
frame.pack(pady=10)

task_listbox = tk.Listbox(frame, font=("Helvetica", 12), width=28, height=10, bg="#ffffff", fg="#333333", selectbackground="#a6a6a6")
task_listbox.pack(side=tk.LEFT, fill=tk.BOTH)

scrollbar = tk.Scrollbar(frame)
scrollbar.pack(side=tk.RIGHT, fill=tk.BOTH)

task_listbox.config(yscrollcommand=scrollbar.set)
scrollbar.config(command=task_listbox.yview)

delete_button = tk.Button(root, text="Delete Selected", font=("Helvetica", 11), bg="#f44336", fg="white", width=20, command=delete_task)
delete_button.pack(pady=5)

clear_button = tk.Button(root, text="Clear All Tasks", font=("Helvetica", 11), bg="#ff9800", fg="white", width=20, command=clear_all)
clear_button.pack(pady=5)

load_tasks()

root.mainloop()