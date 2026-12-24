from tkinter import *
from tkinter import messagebox
import mysql.connector
from dp import *
x = Tk()
x.title("Abdulraheman's Sales App")
x.geometry("800x700")
x.resizable(FALSE, FALSE)
x.configure(bg="#F0F4F8")  # Light background color

def exit():
    w=messagebox.askyesno("Warning!","Do you really want to exit?")
    if w==YES:
        x.destroy()
    else:
        pass

def sales():
    import subprocess
    import sys
    subprocess.Popen([sys.executable, "sales.py"])
    
def sales_report():
    import subprocess
    import sys
    subprocess.Popen([sys.executable, "sales_report.py"])

def all():
    messagebox.showinfo("Information", "This feature is under development.")

# Top Title Banner
title_label = Label(
    x,
    text="Abdulraheman's Sales & Billing App",
    font=("Calibri", 26, "bold"),
    bg="#1E293B",
    fg="white",
    pady=18
)
title_label.pack(fill=X)

# Frame to hold all buttons in the center
frame = Frame(x, bg="#F0F4F8")
frame.pack(pady=30)

# Row 0
b1 = Button(frame, text="Dashboard", font=("Calibri", 22, "bold"), width=15, height=2, bg="white", fg="#1E293B",command=all)
b1.grid(row=0, column=0, padx=25, pady=15)

b2 = Button(frame, text="Inventory", font=("Calibri", 22, "bold"), width=15, height=2, bg="white", fg="#1E293B",command=all)
b2.grid(row=0, column=1, padx=25, pady=15)

# Row 1
b3 = Button(frame, text="Sales", font=("Calibri", 22, "bold"), width=15, height=2, bg="white", fg="#1E293B",command=sales)
b3.grid(row=1, column=0, padx=25, pady=15)

b4 = Button(frame, text="Suppliers", font=("Calibri", 22, "bold"), width=15, height=2, bg="white", fg="#1E293B",command=all)
b4.grid(row=1, column=1, padx=25, pady=15)

# Row 2
b5 = Button(frame, text="Purchase", font=("Calibri", 22, "bold"), width=15, height=2, bg="white", fg="#1E293B",command=all)
b5.grid(row=2, column=0, padx=25, pady=15)

b6 = Button(frame, text="Customers", font=("Calibri", 22, "bold"), width=15, height=2, bg="white", fg="#1E293B",command=all)
b6.grid(row=2, column=1, padx=25, pady=15)

# Row 3
b7 = Button(frame, text="Sales Report", font=("Calibri", 22, "bold"), width=15, height=2, bg="white", fg="#1E293B",command=sales_report)
b7.grid(row=3, column=0, padx=25, pady=15)

b8 = Button(frame, text="Exit", font=("Calibri", 22, "bold"), width=15, height=2, bg="#C91616", fg="white", command=exit)
b8.grid(row=3, column=1, padx=25, pady=15)

x.mainloop()
