import tkinter as tk
from tkinter import messagebox
import db_dj


def check_email_dj(email):
    if "@" not in email or "." not in email:
        return False
    parts = email.split("@")
    if len(parts) != 2 or len(parts[0]) == 0:
        return False
    if "." not in parts[1] or len(parts[1]) < 3:
        return False
    return True


def open_register_window_dj(parent):
    reg_win = tk.Toplevel(parent)
    reg_win.title("Regisztráció")
    reg_win.geometry("360x360")

    frame = tk.Frame(reg_win, padx=20, pady=15)
    frame.pack(fill="both", expand=True)

    tk.Label(frame, text="Új felhasználó regisztráció", font=("Arial", 13, "bold")).pack(pady=8)

    tk.Label(frame, text="Teljes név:").pack(anchor="w")
    entry_fullname = tk.Entry(frame, width=35)
    entry_fullname.pack(pady=3)

    tk.Label(frame, text="Email:").pack(anchor="w")
    entry_email = tk.Entry(frame, width=35)
    entry_email.pack(pady=3)

    tk.Label(frame, text="Felhasználónév:").pack(anchor="w")
    entry_username = tk.Entry(frame, width=35)
    entry_username.pack(pady=3)

    tk.Label(frame, text="Jelszó:").pack(anchor="w")
    entry_password = tk.Entry(frame, width=35, show="*")
    entry_password.pack(pady=3)

    tk.Label(frame, text="Jelszó megerősítése:").pack(anchor="w")
    entry_password2 = tk.Entry(frame, width=35, show="*")
    entry_password2.pack(pady=3)

    def do_register_dj():
        fullname = entry_fullname.get().strip()
        email = entry_email.get().strip()
        username = entry_username.get().strip()
        password = entry_password.get().strip()
        password2 = entry_password2.get().strip()

        if fullname == "" or email == "" or username == "" or password == "":
            messagebox.showwarning("Hiba", "Minden mezőt ki kell tölteni!", parent=reg_win)
            return

        if password != password2:
            messagebox.showwarning("Hiba", "A két jelszó nem egyezik!", parent=reg_win)
            return

        if len(password) < 6:
            messagebox.showwarning("Hiba", "A jelszónak legalább 6 karakter hosszúnak kell lennie!", parent=reg_win)
            return

        if not check_email_dj(email):
            messagebox.showwarning("Hiba", "Érvénytelen email formátum!", parent=reg_win)
            return

        ok, msg = db_dj.register_user_dj(fullname, email, username, password)
        if ok:
            messagebox.showinfo("Siker", msg, parent=reg_win)
            reg_win.destroy()
        else:
            messagebox.showerror("Hiba", msg, parent=reg_win)

    tk.Button(frame, text="Regisztráció", width=20, command=do_register_dj).pack(pady=12)
