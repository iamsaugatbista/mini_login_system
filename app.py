import tkinter as tk
from tkinter import messagebox
from auth import signup_user, login_user, delete_user, change_password

root = tk.Tk()
root.title("Mini Login System")
root.geometry("400x400")

current_frame = None

def switch(frame):
    global current_frame
    if current_frame:
        current_frame.destroy()
    current_frame = frame
    current_frame.pack(expand=True)

# ---------- Placeholder helper ----------
def add_placeholder(entry, placeholder, is_password=False):
    def on_focus_in(event):
        if entry.get() == placeholder:
            entry.delete(0, tk.END)
            if is_password:
                entry.config(show="*")
    def on_focus_out(event):
        if entry.get() == "":
            entry.insert(0, placeholder)
            if is_password:
                entry.config(show="")
    entry.insert(0, placeholder)
    if is_password:
        entry.config(show="")
    entry.bind("<FocusIn>", on_focus_in)
    entry.bind("<FocusOut>", on_focus_out)
    return entry

# ---------- Login Screen ----------
def login_screen():
    frame = tk.Frame(root)
    tk.Label(frame, text="Login", font=("Arial", 18)).pack(pady=10)
    username = add_placeholder(tk.Entry(frame), "Username")
    username.pack(pady=5)
    password = add_placeholder(tk.Entry(frame), "Password", is_password=True)
    password.pack(pady=5)
    message = tk.Label(frame, text="", fg="red")
    message.pack()

    def handle_login():
        user = username.get().strip()
        pw = password.get().strip()
        if user == "Username":
            user = ""
        if pw == "Password":
            pw = ""
        ok, msg = login_user(user, pw)
        message.config(text=msg)
        if ok:
            username.delete(0, tk.END)
            password.delete(0, tk.END)
            switch(dashboard_screen(user))

    tk.Button(frame, text="Login", command=handle_login).pack(pady=5)
    tk.Button(frame, text="Signup", command=lambda: switch(signup_screen())).pack(pady=5)
    return frame

# ---------- Signup Screen ----------
def signup_screen():
    frame = tk.Frame(root)
    tk.Label(frame, text="Signup", font=("Arial", 18)).pack(pady=10)
    username = add_placeholder(tk.Entry(frame), "Username")
    username.pack(pady=5)
    password = add_placeholder(tk.Entry(frame), "Password", is_password=True)
    password.pack(pady=5)
    confirm = add_placeholder(tk.Entry(frame), "Confirm Password", is_password=True)
    confirm.pack(pady=5)
    message = tk.Label(frame, text="", fg="red")
    message.pack()

    def handle_signup():
        user = username.get().strip()
        pw = password.get().strip()
        conf = confirm.get().strip()
        if user == "Username":
            user = ""
        if pw == "Password":
            pw = ""
        if conf == "Confirm Password":
            conf = ""
        ok, msg = signup_user(user, pw, conf)
        message.config(text=msg)
        if ok:
            username.delete(0, tk.END)
            password.delete(0, tk.END)
            confirm.delete(0, tk.END)
            switch(login_screen())

    tk.Button(frame, text="Create Account", command=handle_signup).pack(pady=5)
    tk.Button(frame, text="Back", command=lambda: switch(login_screen())).pack(pady=5)
    return frame

# ---------- Dashboard ----------
def dashboard_screen(user):
    frame = tk.Frame(root)
    tk.Label(frame, text=f"Welcome, {user}!", font=("Arial", 18)).pack(pady=10)
    tk.Button(frame, text="Logout", command=lambda: switch(login_screen())).pack(pady=5)

    # Delete Account with password verification
    def handle_delete():
        popup = tk.Toplevel()
        popup.title("Delete Account")
        popup.geometry("300x150")
        tk.Label(popup, text="Enter your password to delete account:").pack(pady=5)
        pw_entry = tk.Entry(popup, show="*")
        pw_entry.pack(pady=5)

        def confirm_delete():
            pw = pw_entry.get().strip()
            ok, msg = delete_user(user, pw)
            messagebox.showinfo("Delete Account", msg)
            if ok:
                popup.destroy()
                switch(login_screen())

        tk.Button(popup, text="Delete Account", fg="white", bg="red", command=confirm_delete).pack(pady=10)

    tk.Button(frame, text="Delete Account", fg="red", command=handle_delete).pack(pady=5)

    # Change Password
    def handle_change_password():
        popup = tk.Toplevel()
        popup.title("Change Password")
        popup.geometry("300x250")

        tk.Label(popup, text="Current Password").pack(pady=5)
        old_pw = tk.Entry(popup, show="*")
        old_pw.pack(pady=5)

        tk.Label(popup, text="New Password").pack(pady=5)
        new_pw = tk.Entry(popup, show="*")
        new_pw.pack(pady=5)

        tk.Label(popup, text="Confirm New Password").pack(pady=5)
        conf_pw = tk.Entry(popup, show="*")
        conf_pw.pack(pady=5)

        def submit_change():
            old = old_pw.get().strip()
            new = new_pw.get().strip()
            conf = conf_pw.get().strip()
            if new != conf:
                messagebox.showerror("Error", "New passwords do not match!")
                return
            ok, msg = change_password(user, old, new, conf)  # <--- fixed
            messagebox.showinfo("Change Password", msg)
            if ok:
                popup.destroy()

        tk.Button(popup, text="Change Password", command=submit_change).pack(pady=10)

    tk.Button(frame, text="Change Password", command=handle_change_password).pack(pady=5)

    return frame

# Start app with login screen
switch(login_screen())
root.mainloop()
