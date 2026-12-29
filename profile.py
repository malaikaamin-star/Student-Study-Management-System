
import tkinter as tk
from tkinter import messagebox

# Main window
root = tk.Tk()
root.title("Student Information System")
root.geometry("650x650")
root.configure(bg="#eef2f7")
root.resizable(False, False)

# Header
header = tk.Frame(root, bg="#23395d", height=100)
header.pack(fill="x")

tk.Label(
    header, text="STUDENT INFORMATION SYSTEM",
    font=("Arial", 19, "bold"),
    bg="#23395d", fg="white"
).pack(pady=(22, 5))

tk.Label(
    header, text="Enter your details below",
    font=("Arial", 10),
    bg="#23395d", fg="#dbeafe"
).pack()

# Input area
form = tk.Frame(root, bg="#eef2f7")
form.pack(padx=45, pady=20, fill="x")

def create_field(label_text):
    tk.Label(
        form, text=label_text,
        font=("Arial", 11, "bold"),
        bg="#eef2f7", fg="#23395d"
    ).pack(anchor="w", pady=(8, 5))

    entry = tk.Entry(
        form, font=("Arial", 12),
        relief="solid", bd=1
    )
    entry.pack(fill="x", ipady=8)
    return entry

name_entry = create_field("Student Name")
reg_entry = create_field("Registration Number")
dept_entry = create_field("Department")

# Result area
result = tk.LabelFrame(
    root, text=" Student Details ",
    font=("Arial", 12, "bold"),
    bg="white", fg="#23395d",
    padx=15, pady=15
)
result.pack(fill="both", padx=45, pady=10)

output = tk.Label(
    result,
    text="Your student information will appear here.",
    font=("Arial", 11),
    bg="white", fg="#475569",
    justify="left", anchor="w"
)
output.pack(fill="x", pady=8)

# Display button function
def display_info():
    name = name_entry.get().strip()
    reg = reg_entry.get().strip()
    dept = dept_entry.get().strip()

    if not name or not reg or not dept:
        messagebox.showwarning(
            "Missing Information",
            "Please fill in all fields!"
        )
        return

    output.config(
        text=f"Student Name: {name}\n\n"
             f"Registration Number: {reg}\n\n"
             f"Department: {dept}",
        fg="#166534"
    )

# Clear button function
def clear_fields():
    name_entry.delete(0, tk.END)
    reg_entry.delete(0, tk.END)
    dept_entry.delete(0, tk.END)
    output.config(
        text="Your student information will appear here.",
        fg="#475569"
    )
    name_entry.focus()

# Buttons
buttons = tk.Frame(root, bg="#eef2f7")
buttons.pack(pady=12)

tk.Button(
    buttons, text="Display Information",
    command=display_info,
    bg="#2563eb", fg="white",
    font=("Arial", 10, "bold"),
    padx=12, pady=10, cursor="hand2"
).grid(row=0, column=0, padx=5)

tk.Button(
    buttons, text="Clear",
    command=clear_fields,
    bg="#64748b", fg="white",
    font=("Arial", 10, "bold"),
    padx=22, pady=10, cursor="hand2"
).grid(row=0, column=1, padx=5)

tk.Button(
    buttons, text="Exit",
    command=root.destroy,
    bg="#dc2626", fg="white",
    font=("Arial", 10, "bold"),
    padx=22, pady=10, cursor="hand2"
).grid(row=0, column=2, padx=5)

# Start application
root.mainloop()
