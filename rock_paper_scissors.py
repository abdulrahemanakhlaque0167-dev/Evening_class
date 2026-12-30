
from tkinter import *
from tkinter import messagebox
import random

c = ["rock", "paper", "scissors"]

def exit():
    w=messagebox.askyesno("Alert","Do you really want to exit")
    if w==YES:
        x.destroy()
    else:
        pass

def rock():
    r = random.choice(c)

    if r == "paper":
        messagebox.showinfo("Info", "You lost! The bot chose Paper.")
    elif r == "rock":
        messagebox.showinfo("Info", "It's a draw! You both chose Rock.")
    else:
        messagebox.showinfo("Info", "You won! The bot chose Scissors.")

def paper():
    r = random.choice(c)

    if r == "paper":
        messagebox.showinfo("Info", "It's a draw! You both chose Paper.")
    elif r == "rock":
        messagebox.showinfo("Info", "You won! The bot chose Rock.")
    else:
        messagebox.showinfo("Info", "You lost! The bot chose Scissors.")

def scissors():
    r = random.choice(c)

    if r == "paper":
        messagebox.showinfo("Info", "You won! The bot chose Paper.")
    elif r == "rock":
        messagebox.showinfo("Info", "You lost! The bot chose Rock.")
    else:
        messagebox.showinfo("Info", "It's a draw! You both chose Scissors.")


# Main Window
x = Tk()
x.title("Rock Paper Scissors - Game")
x.geometry("800x600")
x.resizable(FALSE, FALSE)
x.config(bg="#172554")

# Main Heading
l1 = Label(
    x,
    text="ROCK PAPER SCISSORS",
    font=("Calibri", 30, "bold"),
    bg="#172554",
    fg="#F8FAFC"
)
l1.pack(pady=25)

# Subtitle
l2 = Label(
    x,
    text="Choose your weapon and defeat the bot!",
    font=("Calibri", 16),
    bg="#172554",
    fg="#93C5FD"
)
l2.pack(pady=5)

# Buttons Frame
f1 = Frame(x, bg="#172554")
f1.pack(pady=35)

# Rock Button
b1 = Button(
    f1,
    text="🪨 ROCK",
    font=("Calibri", 20, "bold"),
    width=15,
    bg="#2563EB",
    fg="white",
    activebackground="#1D4ED8",
    activeforeground="white",
    relief="flat",
    cursor="hand2",
    command=rock
)
b1.pack(pady=12)

# Paper Button
b2 = Button(
    f1,
    text="📄 PAPER",
    font=("Calibri", 20, "bold"),
    width=15,
    bg="#0891B2",
    fg="white",
    activebackground="#0E7490",
    activeforeground="white",
    relief="flat",
    cursor="hand2",
    command=paper
)
b2.pack(pady=12)

# Scissors Button
b3 = Button(
    f1,
    text="✂ SCISSORS",
    font=("Calibri", 20, "bold"),
    width=15,
    bg="#7C3AED",
    fg="white",
    activebackground="#6D28D9",
    activeforeground="white",
    relief="flat",
    cursor="hand2",
    command=scissors
)
b3.pack(pady=12)

# Bottom Buttons
f2 = Frame(x, bg="#172554")
f2.pack(pady=10)

b4 = Button(
    f2,
    text="RESET",
    font=("Calibri", 14, "bold"),
    width=12,
    bg="#F59E0B",
    fg="black",
    relief="flat",
    cursor="hand2",
    command=lambda: messagebox.showinfo(
        "Reset", "Game ready! Choose your next move."
    )
)
b4.grid(row=0, column=0, padx=15)

b5 = Button(
    f2,
    text="EXIT",
    font=("Calibri", 14, "bold"),
    width=12,
    bg="#DC2626",
    fg="white",
    relief="flat",
    cursor="hand2",
    command=exit
)
b5.grid(row=0, column=1, padx=15)

# Footer
l3 = Label(
    x,
    text="Developed using Python & Tkinter",
    font=("Calibri", 11),
    bg="#172554",
    fg="#94A3B8"
)
l3.pack(side=BOTTOM, pady=12)

x.mainloop()
