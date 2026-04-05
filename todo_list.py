import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("To-Do List")
root.geometry("400x400")

tasks = []

def add_task():
    task = task_entry.get()
    if task.strip() != "":
        tasks.append(task)
        update_task_list()
        task_entry.delete(0, tk.END)
        messagebox.showinfo("Success", " Task added successfully!")
    else:
        messagebox.showwarning("Warning", " Please enter a task!")

def delete_task():
    try:
        selected_index = task_listbox.curselection()[0]
        removed_task = tasks.pop(selected_index)
        update_task_list()
        messagebox.showinfo("Deleted", f"Task '{removed_task}' deleted!")
    except IndexError:
        messagebox.showwarning("Warning", " No task selected!")

def update_task_list():
    task_listbox.delete(0, tk.END)
    for task in tasks:
        task_listbox.insert(tk.END, task)

def delete_on_double_click(event):
    delete_task()

task_entry = tk.Entry(root, width=30)
task_entry.pack(pady=10)

add_button = tk.Button(root, text="Add Task", width=20, command=add_task)
add_button.pack(pady=5)

delete_button = tk.Button(root, text="Delete Selected Task", width=20, command=delete_task)
delete_button.pack(pady=5)

task_listbox = tk.Listbox(root, width=50)
task_listbox.pack(pady=10)
task_listbox.bind("<Double-1>", delete_on_double_click)

exit_button = tk.Button(root, text="Exit", width=20, command=root.destroy)
exit_button.pack(pady=10)

root.mainloop()