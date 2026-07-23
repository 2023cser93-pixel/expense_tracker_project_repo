import tkinter as tk
from tkinter import ttk, messagebox
import csv
import os

# Create main window
root = tk.Tk()
root.title("Expense Tracker")
root.geometry("750x550")
root.resizable(False, False)

# -----------------------------
# Variables
# -----------------------------

date_var = tk.StringVar()
category_var = tk.StringVar()
amount_var = tk.StringVar()

# -----------------------------
# Title
# -----------------------------

title_label = tk.Label(
    root,
    text="Expense Tracker",
    font=("Arial", 24, "bold")
)
title_label.pack(pady=20)

# -----------------------------
# Input Frame
# -----------------------------

input_frame = tk.Frame(root)
input_frame.pack(pady=10)

# Date
tk.Label(
    input_frame,
    text="Date (DD-MM-YYYY):",
    font=("Arial", 12)
).grid(row=0, column=0, padx=10, pady=10)

date_entry = tk.Entry(
    input_frame,
    textvariable=date_var,
    width=20
)
date_entry.grid(row=0, column=1, padx=10)

# Category
tk.Label(
    input_frame,
    text="Category:",
    font=("Arial", 12)
).grid(row=1, column=0, padx=10, pady=10)

category_box = ttk.Combobox(
    input_frame,
    textvariable=category_var,
    values=[
        "Food",
        "Travel",
        "Shopping",
        "Bills",
        "Education",
        "Entertainment",
        "Other"
    ],
    width=18,
    state="readonly"
)
category_box.grid(row=1, column=1, padx=10)

# Amount
tk.Label(
    input_frame,
    text="Amount (₹):",
    font=("Arial", 12)
).grid(row=2, column=0, padx=10, pady=10)

amount_entry = tk.Entry(
    input_frame,
    textvariable=amount_var,
    width=20
)
amount_entry.grid(row=2, column=1, padx=10)


# -----------------------------
# Expense Table
# -----------------------------

columns = ("Date", "Category", "Amount")

expense_table = ttk.Treeview(
    root,
    columns=columns,
    show="headings",
    height=10
)

expense_table.heading(
    "Date",
    text="Date"
)

expense_table.heading(
    "Category",
    text="Category"
)

expense_table.heading(
    "Amount",
    text="Amount (₹)"
)

expense_table.column(
    "Date",
    width=180
)

expense_table.column(
    "Category",
    width=180
)

expense_table.column(
    "Amount",
    width=180
)

expense_table.pack(pady=20)


# -----------------------------
# Add Expense
# -----------------------------

def add_expense():

    date = date_var.get()
    category = category_var.get()
    amount = amount_var.get()

    if date == "" or category == "" or amount == "":
        messagebox.showwarning(
            "Warning",
            "Please fill all fields!"
        )
        return

    try:
        amount = float(amount)
    except ValueError:
        messagebox.showerror(
            "Error",
            "Please enter a valid amount!"
        )
        return

    expense_table.insert(
        "",
        tk.END,
        values=(date, category, amount)
    )

    date_var.set("")
    category_var.set("")
    amount_var.set("")

    update_total()


# -----------------------------
# Delete Expense
# -----------------------------

def delete_expense():

    selected_item = expense_table.selection()

    if not selected_item:
        messagebox.showwarning(
            "Warning",
            "Please select an expense to delete!"
        )
        return

    for item in selected_item:
        expense_table.delete(item)

    update_total()


# -----------------------------
# Calculate Total
# -----------------------------

def update_total():

    total = 0

    for item in expense_table.get_children():

        values = expense_table.item(item)["values"]

        total += float(values[2])

    total_label.config(
        text=f"Total Expenses: ₹{total:.2f}"
    )


# -----------------------------
# Save Expenses
# -----------------------------

def save_expenses():

    with open(
        "expenses.csv",
        "w",
        newline=""
    ) as file:

        writer = csv.writer(file)

        writer.writerow(
            ["Date", "Category", "Amount"]
        )

        for item in expense_table.get_children():

            values = expense_table.item(item)["values"]

            writer.writerow(values)

    messagebox.showinfo(
        "Success",
        "Expenses saved successfully!"
    )


# -----------------------------
# Load Expenses
# -----------------------------

def load_expenses():

    if not os.path.exists("expenses.csv"):
        messagebox.showwarning(
            "Warning",
            "No saved expenses found!"
        )
        return

    expense_table.delete(
        *expense_table.get_children()
    )

    with open(
        "expenses.csv",
        "r"
    ) as file:

        reader = csv.DictReader(file)

        for row in reader:

            expense_table.insert(
                "",
                tk.END,
                values=(
                    row["Date"],
                    row["Category"],
                    row["Amount"]
                )
            )

    update_total()


# -----------------------------
# Buttons
# -----------------------------

button_frame = tk.Frame(root)
button_frame.pack(pady=10)

tk.Button(
    button_frame,
    text="Add Expense",
    width=15,
    command=add_expense
).grid(row=0, column=0, padx=5)

tk.Button(
    button_frame,
    text="Delete Expense",
    width=15,
    command=delete_expense
).grid(row=0, column=1, padx=5)

tk.Button(
    button_frame,
    text="Save Expenses",
    width=15,
    command=save_expenses
).grid(row=0, column=2, padx=5)

tk.Button(
    button_frame,
    text="Load Expenses",
    width=15,
    command=load_expenses
).grid(row=0, column=3, padx=5)


# -----------------------------
# Total Label
# -----------------------------

total_label = tk.Label(
    root,
    text="Total Expenses: ₹0.00",
    font=("Arial", 16, "bold")
)

total_label.pack(pady=15)


# Start application
root.mainloop()