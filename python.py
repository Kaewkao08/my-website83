from tkinter import *
from tkinter import messagebox
import pyqrcode
from PIL import ImageTk, Image

root = Tk()
root.title("โปรแกรมสร้าง QR code")

def create_qrcode():
    name = name_entry.get().strip()
    url = link_entry.get().strip()

    if name == "" or url == "":
        messagebox.showwarning("Warning!", "โปรดกรอกชื่อและลิงก์ URL")
        return

    fileName = name + ".png"

    qr = pyqrcode.create(url)
    qr.png(fileName, scale=4)

    img = ImageTk.PhotoImage(Image.open(fileName))
    img_label = Label(root, image=img)
    img_label.image = img
    canvas.create_window(200, 450, window=img_label)

canvas = Canvas(root, width=400, height=600, bg="#868686")
canvas.pack()

title = Label(root, text=" QR Code Generator : GUI & Code", font=("Arial", 15, "bold"))
canvas.create_window(200, 40, window=title)

name_label = Label(root, text="QR Code Name", font=('Arial', 15), bg="#00ffff")
canvas.create_window(200, 100, window=name_label)

name_entry = Entry(root, font=('Arial', 15))
canvas.create_window(200, 140, window=name_entry)

link_label = Label(root, text="URL", font=('Arial', 15), bg="#00ffff")
canvas.create_window(200, 180, window=link_label)

link_entry = Entry(root, font=('Arial', 15), width=25)
canvas.create_window(200, 220, window=link_entry)

btn = Button(root, text="Generate", font=('Arial', 15), bg="#e96969", command=create_qrcode)
canvas.create_window(200, 270, window=btn)

root.mainloop()