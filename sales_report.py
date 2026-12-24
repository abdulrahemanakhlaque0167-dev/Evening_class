from tkinter import messagebox
import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="bismillah",
    database="sales_management"
)

mycursor = conn.cursor()

from tkinter import *
from tkinter import ttk

x = Tk()
x.geometry("1030x600")
x.title("SALES REPORT")
x.resizable(FALSE, FALSE)
x.configure(bg="#EAF4F8")

# Colors
blue = "#123B5D"
light_blue = "#EAF4F8"
white = "#FFFFFF"

# Heading
heading = Label(
    x,
    text="SALES REPORT",
    font=("Calibri", 28, "bold"),
    bg=light_blue,
    fg=blue
)
heading.pack(pady=15)

# Main Frame
frame = Frame(x, bg=white)
frame.pack(fill=BOTH, expand=True, padx=20, pady=10)

# Treeview Style
style = ttk.Style()
style.theme_use("clam")

style.configure(
    "Treeview",
    background=white,
    foreground="#263238",
    rowheight=38,
    fieldbackground=white,
    font=("Calibri", 12)
)

style.configure(
    "Treeview.Heading",
    background=blue,
    foreground=white,
    font=("Calibri", 13, "bold"),
    relief="flat",
    padding=10
)

style.map(
    "Treeview",
    background=[("selected", "#90CAF9")],
    foreground=[("selected", "#123B5D")]
)

# Scrollbar
scroll = Scrollbar(frame, orient=VERTICAL)

# Treeview
treeview = ttk.Treeview(
    frame,
    columns=("Product Name", "Customer Name", "Quantity", "Price"),
    show="tree headings",
    yscrollcommand=scroll.set
)

scroll.config(command=treeview.yview)
scroll.pack(side=RIGHT, fill=Y)

# Headings
treeview.heading("#0", text="No")
treeview.heading("Product Name", text="Product Name")
treeview.heading("Customer Name", text="Customer Name")
treeview.heading("Quantity", text="Quantity")
treeview.heading("Price", text="Price")

# Column Widths
treeview.column("#0", width=80, anchor=CENTER)
treeview.column("Product Name", width=220, anchor=CENTER)
treeview.column("Customer Name", width=220, anchor=CENTER)
treeview.column("Quantity", width=150, anchor=CENTER)
treeview.column("Price", width=180, anchor=CENTER)

# Fetch Data
mycursor.execute("SELECT * FROM sales")

for i in mycursor:
    treeview.insert("","end",text=i[0],values=i[1:])

treeview.pack(fill=BOTH, expand=True)

# Footer Frame
footer = Frame(x, bg=light_blue)
footer.pack(fill=X, pady=8, padx=20)

Label(
    footer,
    text="SALES MANAGEMENT SYSTEM",
    font=("Calibri", 10, "bold"),
    bg=light_blue,
    fg="#607D8B"
).pack(side=LEFT)

# Exit Function
def exit_app():
    q=messagebox.askyesno("Alert","Do you really want to exit")
    if q==YES:
        mycursor.close()
        conn.close()
        x.destroy()
    else:
        pass

# Exit Button
Button(
    footer,
    text="EXIT",
    font=("Calibri", 18, "bold"),
    bg="#B22222",
    fg=white,
    activebackground="#8B0000",
    activeforeground=white,
    width=15,
    relief=FLAT,
    cursor="hand2",
    command=exit_app
).pack(side=RIGHT)

x.mainloop()
