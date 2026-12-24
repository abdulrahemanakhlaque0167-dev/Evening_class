
from tkinter import *
from tkinter import messagebox
from dp import *


# COLOUR THEME
dark_blue = "#142D4E"
white = "#F1F5F9"
light_blue = "#DCEAF7"
blue = "#00B4D8"
red = "#DC2626"

def exit():
    w=messagebox.askyesno("Warning!","Do you really want to exit?")
    if w==YES:
        x.destroy()
    else:
        pass

x = Tk()
x.geometry("800x800")
x.title("Sales Window")
x.resizable(FALSE, FALSE)
x.configure(bg=dark_blue)

product=StringVar()
quantity=StringVar()
customer_name=StringVar()
total_price=StringVar()

def save():
    
    p = product.get()
    q = quantity.get()
    c = customer_name.get()
    t = total_price.get()

    if p=="" or q=="" or c=="" or t=="":
        messagebox.showwarning("Input Error", "Please fill in all fields.")
        return
    else:
        messagebox.showinfo("Sales Information", "Sales information saved successfully!")
        e1.delete(0, END)
        e2.delete(0, END)
        e3.delete(0, END)
        e4.delete(0, END)

        Q1='''
        INSERT INTO sales (product_name, customer_name, quantity,price)
        VALUES (%s, %s, %s, %s)
        '''
        V1=(p, c, q,t)

        mycursor.execute(Q1,V1)
        conn.commit()

# MAIN HEADING
heading = Label(
    x,
    text="SALES MANAGEMENT",
    font=("Calibri", 30, "bold"),
    bg=dark_blue,
    fg=white
)
heading.pack(pady=(25, 5))

subtitle = Label(
    x,
    text="Enter Product and Customer Details",
    font=("Calibri", 14),
    bg=dark_blue,
    fg="#A9C4DC"
)
subtitle.pack(pady=(0, 15))

# SEPARATOR
separator = Frame(x, bg=blue, height=3, width=650)
separator.pack(pady=10)

# FORM FRAME
form = Frame(x, bg=dark_blue)
form.pack(pady=20)

# CUSTOMER NAME
l3 = Label(
    form,
    text="Customer Name",
    font=("Calibri", 21, "bold"),
    bg=dark_blue,
    fg=white,
    width=17,
    anchor="w"
)
l3.grid(row=1, column=0, padx=15, pady=18)

e3 = Entry(
    form,
    font=("Calibri", 20),
    bg=light_blue,
    insertbackground=dark_blue,
    relief=FLAT,
    bd=0,
    width=23,
    textvariable=customer_name
)
e3.grid(row=1, column=1, padx=15, pady=18, ipady=9)

# PRODUCT NAME
l1 = Label(
    form,
    text="Product Name",
    font=("Calibri", 21, "bold"),
    bg=dark_blue,
    fg=white,
    width=17,
    anchor="w"
)
l1.grid(row=2, column=0, padx=15, pady=18)

e1 = Entry(
    form,
    font=("Calibri", 20),
    bg=light_blue,
    fg=dark_blue,
    insertbackground=dark_blue,
    relief=FLAT,
    bd=0,
    width=23,
    textvariable=product
)
e1.grid(row=2, column=1, padx=15, pady=18, ipady=9)


# QUANTITY
l2 = Label(
    form,
    text="Quantity",
    font=("Calibri", 21, "bold"),
    bg=dark_blue,
    fg=white,
    width=17,
    anchor="w"
)
l2.grid(row=3, column=0, padx=15, pady=18)

e2 = Entry(
    form,
    font=("Calibri", 20),
    bg=light_blue,
    fg=dark_blue,
    insertbackground=dark_blue,
    relief=FLAT,
    bd=0,
    width=23,
    textvariable=quantity
)
e2.grid(row=3, column=1, padx=15, pady=18, ipady=9)


# price
l4 = Label(
    form,
    text="Price",
    font=("Calibri", 21, "bold"),
    bg=dark_blue,
    fg=white,
    width=17,
    anchor="w"
)
l4.grid(row=4, column=0, padx=15, pady=18)

e4 = Entry(
    form,
    font=("Calibri", 20),
    bg=light_blue,
    fg=dark_blue,
    insertbackground=dark_blue,
    relief=FLAT,
    bd=0,
    width=23,
    textvariable=total_price
)
e4.grid(row=4, column=1, padx=15, pady=18, ipady=9) 

# Enter Button
b1=Button(
    form,
    text="Add Data",
    font=("Calibri", 21, "bold"),
    bg=dark_blue,
    fg=white,
    width=15,
    command=save
)

b1.grid(row=5,column=0,padx=15,pady=18,ipady=9)

b2=Button(
    form,
    text="Exit",
    font=("Calibri", 21, "bold"),
    bg=red,
    fg=white,
    width=15,
    command=exit
)


b2.grid(row=5,column=1,padx=15,pady=18,ipady=9)

x.mainloop()

#TRIED TO MADE CUSTOMER BUTTON
'''
import mysql.connector
from tkinter import *
from tkinter import messagebox
from tkinter import ttk

conn=mysql.connector.connect(
    host="localhost",
    user="root",
    password="bismillah",
    database="sales_management"
)
mycursor=conn.cursor()
mycursor.execute("SELECT * FROM sales")

for i in mycursor:
    c=i[2]
    print(c)

x = Tk()
x.title("Abdulraheman's Sales App")
x.geometry("800x700")
x.resizable(FALSE, FALSE)

l1=Label(x,text=i[2],font=("Calibri",25,"bold"))
l1.grid()

x.mainloop()
'''