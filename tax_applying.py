
import tkinter as tk
from tkinter import messagebox


def calculate_tax():
    try:
        income = float(income_entry.get())

        if income < 0:
            messagebox.showerror("Error", "Income cannot be negative!")
            return

        tax = 0

        if income > 400000:
            tax += min(income - 400000, 400000) * 0.05

        if income > 800000:
            tax += min(income - 800000, 400000) * 0.10

        if income > 1200000:
            tax += min(income - 1200000, 400000) * 0.15

        if income > 1600000:
            tax += min(income - 1600000, 400000) * 0.20

        if income > 2000000:
            tax += min(income - 2000000, 400000) * 0.25

        if income > 2400000:
            tax += (income - 2400000) * 0.30

        cess = tax * 0.04
        total_tax = tax
        remaining_income = income - total_tax

        result_label.config(
            text=(
                f"Annual Income: ₹{income:,.2f}\n\n"
                f"Income Tax: ₹{tax:,.2f}\n"
                f"--------------------------------\n"
                f"Income After Tax: ₹{remaining_income:,.2f}"
            )
        )

    except ValueError:
        messagebox.showerror(
            "Invalid Input",
            "Please enter a valid annual income!"
        )


def clear_fields():
    income_entry.delete(0, tk.END)
    result_label.config(text="")
    income_entry.focus()

def exit_app():
    table.destroy()

table = tk.Tk()

table.title("Indian Income Tax Calculator")
table.geometry("800x650")
table.resizable(False, False)
table.config(bg="#EAF4F8")

header = tk.Label(
    table,
    text="INDIAN INCOME TAX CALCULATOR",
    font=("Calibri", 25, "bold"),
    bg="#EAF4F8",
    fg="#123B5D"
)
header.pack(pady=25)

subheading = tk.Label(
    table,
    text="New Tax Regime | FY 2026-27 | Without Rebate",
    font=("Calibri", 14),
    bg="#EAF4F8",
    fg="#456579"
)
subheading.pack(pady=5)

income_label = tk.Label(
    table,
    text="Enter Annual Income (₹)",
    font=("Calibri", 16, "bold"),
    bg="#EAF4F8",
    fg="#123B5D"
)
income_label.pack(pady=15)

income_entry = tk.Entry(
    table,
    font=("Calibri", 18),
    width=25,
    justify="center",
    bg="white",
    fg="#123B5D"
)
income_entry.pack(pady=5)

button_frame = tk.Frame(table, bg="#EAF4F8")
button_frame.pack(pady=20)

calculate_button = tk.Button(
    button_frame,
    text="CALCULATE TAX",
    font=("Calibri", 13, "bold"),
    bg="#1769AA",
    fg="white",
    width=18,
    command=calculate_tax
)
calculate_button.grid(row=0, column=0, padx=10)

clear_button = tk.Button(
    button_frame,
    text="CLEAR",
    font=("Calibri", 13, "bold"),
    bg="#E0A526",
    fg="white",
    width=12,
    command=clear_fields
)
clear_button.grid(row=0, column=1, padx=10)

exit_button = tk.Button(
    button_frame,
    text="EXIT",
    font=("Calibri", 13, "bold"),
    bg="#B83232",
    fg="white",
    width=12,
    command=exit_app
)
exit_button.grid(row=0, column=2, padx=10)

result_label = tk.Label(
    table,
    text="",
    font=("Calibri", 16, "bold"),
    bg="#EAF4F8",
    fg="#123B5D",
    justify="center"
)
result_label.pack(pady=20)

footer = tk.Label(
    table,
    text="Tax calculated progressively as per the New Tax Regime slabs.",
    font=("Calibri", 10),
    bg="#EAF4F8",
    fg="#456579"
)
footer.pack(side="bottom", pady=15)

table.mainloop()
