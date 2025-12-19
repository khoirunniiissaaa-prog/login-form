import tkinter as tk
from tkinter import messagebox
master = tk.Tk()
master.title("Login Form")
tk.Label(master, text="Username:").grid(row=0, column=0)
tk.Label(master, text="Password:").grid(row=1, column=0)

e_username= tk.Entry(master)
e_password = tk.Entry(master)

e_username.grid(row=0, column=1)
e_password.grid(row=1, column=1)

def login ():
    try:
        username = e_username.get()
        password = e_password.get()
        if username.isdigit():
            messagebox.showerror("Input Error", " Username harus huruf, bukan angka!")
           
        if password.isalpha():
            messagebox.showerror("Input Error", " Password harus angka, bukan huruf!")
        
        if username == "admin" and password == "161178":
            messagebox.showinfo("Login Info", "Login Berhasil")      
        else:
            messagebox.showerror("Login Info", "Login Gagal")

    except ValueError as salah:
        messagebox.showerror("Input Error", str(salah))

bt_login = tk.Button(master, text="Login", command=login)
bt_login.grid(row=3, column=1, sticky=tk.W, pady=4)
master.mainloop()