from tkinter import *
from tkinter import messagebox
import os

root = Tk()

root.title("System Control App")
root.geometry("600x450")
root.configure(bg="#1E1E1E")


def restart():

    if messagebox.askyesno(
        "Restart",
        "Do you want to restart your computer?"
    ):
        os.system("shutdown /r /t 1")


def restart_timer():

    if messagebox.askyesno(
        "Restart",
        "Restart after 20 seconds?"
    ):
        os.system("shutdown /r /t 20")


def logout():

    if messagebox.askyesno(
        "Logout",
        "Do you want to logout?"
    ):
        os.system("shutdown -l")


def shutdown():

    if messagebox.askyesno(
        "Shutdown",
        "Do you want to shutdown your computer?"
    ):
        os.system("shutdown /s /t 1")


def cancel_shutdown():

    os.system("shutdown /a")

    messagebox.showinfo(
        "Success",
        "Shutdown Cancelled"
    )


heading = Label(
    root,
    text="System Control Panel",
    font=("Segoe UI", 24, "bold"),
    bg="#1E1E1E",
    fg="white"
)

heading.pack(pady=20)


Button(
    root,
    text="Restart",
    command=restart,
    bg="#28A745",
    fg="white",
    font=("Segoe UI", 14, "bold"),
    width=20
).pack(pady=10)


Button(
    root,
    text="Restart After 20 Sec",
    command=restart_timer,
    bg="#007BFF",
    fg="white",
    font=("Segoe UI", 14, "bold"),
    width=20
).pack(pady=10)


Button(
    root,
    text="Logout",
    command=logout,
    bg="#FFC107",
    font=("Segoe UI", 14, "bold"),
    width=20
).pack(pady=10)


Button(
    root,
    text="Shutdown",
    command=shutdown,
    bg="#DC3545",
    fg="white",
    font=("Segoe UI", 14, "bold"),
    width=20
).pack(pady=10)


Button(
    root,
    text="Cancel Shutdown",
    command=cancel_shutdown,
    bg="#6C757D",
    fg="white",
    font=("Segoe UI", 14, "bold"),
    width=20
).pack(pady=10)


root.mainloop()