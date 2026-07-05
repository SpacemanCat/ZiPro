import tkinter as tk
import os
import shutil

window = tk.Tk()
window.title("ZiPro")
window.resizable(0, 0)
window.geometry("280x280")
logo = tk.PhotoImage(file="logo.png")
window.iconphoto(True, logo)
window.config(bg = "#fcee51")



window.mainloop()