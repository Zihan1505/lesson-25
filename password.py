import random
import string
from tkinter import messagebox
from tkinter import *
root = Tk()
root.title("Password generator")
root.geometry("400x300")
root.resizable(False,False)
def generate_password():
    try:
        length = int(length_entry.get())
        if length < 4:
            messagebox.showwarning("Warning, too little characters selected")
            return
        chars = string.ascii_letters + string.digits + string.punctuation
        password = "".join(random.choice(chars) for _ in range(length))
        password_entry.delete(0, END)
        password_entry.insert(0, password)
    except ValueError:
        messagebox.showerror("Error, please put a bigger number")
def copy_password():
    root.clipboard_clear()
    root.clipboard_append(password_entry.get())
    messagebox.showinfo("Copied, password copied to clipboard")
Label(root, text="Password Generator",
      font=("Arial", 18, "bold")).pack(pady=10)
Label(root, text="Password Length:").pack()
length_entry = Entry(root, justify="center")
length_entry.pack(pady=5)
length_entry.insert(0, "8")
Button(root, text="Generate Password",
       command=generate_password,
       bg="green", fg="white").pack(pady=10)
password_entry = Entry(root, font=("Arial", 14), justify="center")
password_entry.pack(pady=5, fill="x", padx=20)
Button(root, text="Copy Password", 
       command = copy_password,
       bg="blue", fg="white").pack(pady=10)
root.mainloop()