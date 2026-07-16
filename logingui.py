import tkinter as tk
from tkinter import messagebox

registered_username = ""
registered_password = ""


window = tk.Tk()
window.title("Login System")
window.geometry("300x200")

tk.Label(window, text="username"). pack()
username_entry=tk.Entry(window)
username_entry. pack()

tk.Label (window,text="password").pack()
password_entry=tk.Entry(window,show="*")
password_entry. pack()

def register():
    global registered_username, registered_password

    username = username_entry.get()
    password = password_entry.get()

    if username == "" or password == "":
        messagebox.showerror("Error", "Please fill in all fields.")
    else:
        registered_username = username
        registered_password = password
        messagebox.showinfo("Success", "Registration Successful!\nYou can now log in.")

        username_entry.delete(0, tk.END)
        password_entry.delete(0, tk.END)

def login():
    username= username_entry.get()
    password= password_entry. get()

    if username== ""and password=="":
        messagebox.showinfo("success", "login successfull!")
        dashboard()
    else:
        messagebox.showerror("error", "invalid username or password")

def dashboard():
    dash= tk.Toplevel(window)
    dash.title("dashboard")
    dash.geometry("300x200")

    tk.Label(dash, text="Welcome to the Dashboard").pack(pady=10)

    tk.Button(
        dash,
        text="profile",
        command=lambda:messagebox.showinfo(
             "Profile",
            "Username: " + username_entry.get()
        )
    ).pack(pady=5)

    tk.Button(
        dash,
        text="Logout",
        command=dash.destroy
    ).pack(pady=5)

    tk.Button(
        dash,
        text="Exit",
        command=window.destroy
    ).pack(pady=5)
        
    
login_button= tk.Button(window, text="login", command=login)
login_button.pack(pady=10)

register_button = tk.Button(window, text="Register", command=register)
register_button.pack(pady=5)

window.mainloop()