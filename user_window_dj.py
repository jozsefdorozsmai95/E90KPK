import tkinter as tk
import db_dj


def open_user_window_dj(parent, username):
    user_win = tk.Toplevel(parent)
    user_win.title("Felhasználók")
    user_win.geometry("450x380")

    frame = tk.Frame(user_win, padx=20, pady=15)
    frame.pack(fill="both", expand=True)

    tk.Label(frame, text=f"Bejelentkezve: {username}", font=("Arial", 12, "bold")).pack(pady=6)
    tk.Label(frame, text="Felhasználók listája:", font=("Arial", 10)).pack(pady=4)

    textbox = tk.Text(frame, width=48, height=15)
    textbox.pack(pady=8)

    users = db_dj.get_all_users_dj()
    for fullname, email, uname in users:
        textbox.insert("end", f"{fullname} ({uname}) - {email}\n")

    textbox.config(state="disabled")
