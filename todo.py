import tkinter as tk
from tkinter import messagebox
import csv
import os

FILE_NAME = 'tasks.csv'

def load_tasks():
    if not os.path.exists(FILE_NAME):
        return []
    with open(FILE_NAME, newline='', encoding='utf-8') as f:
        return [row[0] for row in csv.reader(f)]

def save_tasks(tasks):
    with open(FILE_NAME, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        for task in tasks:
            writer.writerow([task])

def add_task():
    task = entry.get().strip()
    if task:
        tasks.append(task)
        listbox.insert(tk.END, task)
        entry.delete(0, tk.END)
        save_tasks(tasks)
    else:
        messagebox.showwarning("WARN", "PLEASE ENTER THE LIST")

def delete_task():
    selected = listbox.curselection()
    if selected:
        idx = selected[0]
        listbox.delete(idx)
        del tasks[idx]
        save_tasks(tasks)

app = tk.Tk()
app.title("ToDo List (Python GUI)")
app.geometry("400x400")
app.configure(bg="white")

tasks = load_tasks()

entry = tk.Entry(app, width=30, font=('Arial', 14))
entry.pack(pady=10)

tk.Button(app, text="ADD", command=add_task, bg="blue", fg="black", width=10).pack()

listbox = tk.Listbox(app, width=45, height=15, font=('Arial', 12))
listbox.pack(pady=10)

tk.Button(app, text="DELETE", command=delete_task, bg="blue", fg="BLACK", width=10).pack()

for task in tasks:
    listbox.insert(tk.END, task)

app.mainloop()
