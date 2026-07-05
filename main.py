import tkinter as tk
from tkinter import filedialog
import os
import shutil


window = tk.Tk()
window.title("ZiPro")
window.resizable(0, 0)
window.geometry("280x280")
logo = tk.PhotoImage(file="logo.png")
window.iconphoto(True, logo)
window.config(bg = "#fcee51")

def create_zip():
    print("Create архів")

def unpack_zip():
    print("Розпакувати архів")




bt1 = tk.Button(window, text = "Create ZIP", bg = "#ffeb05", command = create_zip)
bt2 = tk.Button(window, text = "Unpack ZIP", bg = "#ffeb05", command = unpack_zip)
bt3 = tk.Button(window, text = "Chose File", bg = "#ffeb05", command = chose_way)


bt1.grid(row = 0, column = 0, padx = 0)
bt2.grid(row = 0, column = 3, padx = 0)
bt3.grid(row = 2, column = 2)





window.mainloop()