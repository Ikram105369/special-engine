from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk

# Main window setup
root = Tk()
root.title('Denomination Counter')
root.configure(bg='lightblue')
root.geometry('650x400')

# Load and display image
upload = Image.open("sunglasses.png")
upload = upload.resize((300, 300))
image = ImageTk.PhotoImage(upload)

label = Label(root, image=image, bg='darkblue')
label.place(x=180, y=20)

# Welcome text
Label1 = Label(
    root,
    text="Hello there! and welcome to Ikrams taxes.",
    bg='lightblue',
    fg='black',
    font=('Arial', 20, 'bold')
)
Label1.place(relx=0.5, y=340, anchor=CENTER)


# Message box before opening top window
def msg():
    MsgBox = messagebox.showinfo(
        "Alert",
        "User has not paid taxes to the Ikram government!!!"
    )
    if MsgBox:   # ✅ fixed problem
        topwin()


# Button to start
button1 = Button(
    root,
    text="Let's get started!",
    command=msg,
    bg='brown',
    fg='white'
)
button1.place(x=260, y=360)


# Top window for denomination calculation
def topwin():
    top = Toplevel()
    top.title("Ikrams Taxes")
    top.configure(bg='light grey')
    top.geometry("600x350+50+50")

    label = Label(top, text="Enter how many taxes you paid", bg='light cyan')
    label.place(x=50, y=30)

    entry = Entry(top)
    entry.place(x=200, y=30)

    lbl = Label(
        top,
        text="PAY YOUR TAXES",
        bg='light grey'
    )
    lbl.place(x=50, y=70)

    l1 = Label(top, text="2000", bg='light grey')
    l1.place(x=50, y=110)

    l2 = Label(top, text="500", bg='light grey')
    l2.place(x=50, y=150)

    l3 = Label(top, text="100", bg='light grey')
    l3.place(x=50, y=190)

    t1 = Entry(top)
    t1.place(x=200, y=110)

    t2 = Entry(top)
    t2.place(x=200, y=150)

    t3 = Entry(top)
    t3.place(x=200, y=190)

    # Calculator function
    def calculator():
        try:
            amount = int(entry.get())

            note2000 = amount // 2000
            amount = amount - (note2000 * 2000)

            note500 = amount // 500
            amount = amount - (note500 * 500)

            note100 = amount // 100

            t1.delete(0, END)
            t2.delete(0, END)
            t3.delete(0, END)

            t1.insert(END, str(note2000))
            t2.insert(END, str(note500))
            t3.insert(END, str(note100))

        except ValueError:
            messagebox.showerror("Error", "Please enter a valid number.")

    # Button inside top window
    btn = Button(top, text='Check', command=calculator, bg='black', fg='white')
    btn.place(x=240, y=120)


# Run main loop
root.mainloop()
