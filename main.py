import tkinter as tk
from tkinter import messagebox
import db_dj
import register_window_dj
import user_window_dj


class LoginApp_DJ:
    def __init__(self, root):
        self.root = root
        self.root.title("Bejelentkezés")
        self.root.geometry("360x300")

        self.db_ok = db_dj.check_db_dj()

        self.frame = tk.Frame(self.root, padx=20, pady=15)
        self.frame.pack(fill="both", expand=True)

        self.label = tk.Label(self.frame, text="Bejelentkezés", font=("Arial", 14, "bold"))
        self.label.pack(pady=8)

        tk.Label(self.frame, text="Felhasználónév:").pack(anchor="w")
        self.entry_username = tk.Entry(self.frame, width=32)
        self.entry_username.pack(pady=4)

        tk.Label(self.frame, text="Jelszó:").pack(anchor="w")
        self.entry_password = tk.Entry(self.frame, width=32, show="*")
        self.entry_password.pack(pady=4)

        btn_state = "normal" if self.db_ok else "disabled"

        self.btn_login = tk.Button(
            self.frame,
            text="Bejelentkezés",
            width=20,
            command=self.login_user_dj,
            state=btn_state
        )
        self.btn_login.pack(pady=8)

        self.btn_register = tk.Button(
            self.frame,
            text="Regisztráció",
            width=20,
            command=self.open_register_dj,
            state=btn_state
        )
        self.btn_register.pack(pady=4)

        if self.db_ok:
            self.lbl_status = tk.Label(self.frame, text="Excel adatbázis OK (users.xlsx)", fg="green")
        else:
            self.lbl_status = tk.Label(self.frame, text="Nincs Excel kapcsolat (zárd be a fájlt)!", fg="red")
        self.lbl_status.pack(pady=8)

    def open_register_dj(self):
        register_window_dj.open_register_window_dj(self.root)

    def login_user_dj(self):
        username = self.entry_username.get().strip()
        password = self.entry_password.get().strip()

        result = db_dj.validate_user_dj(username, password)
        if result is None:
            messagebox.showerror("Hiba", "Nincs Excel adatbázis kapcsolat!")
            return
        if result:
            messagebox.showinfo("Siker", f"Üdv, {username}!")
            user_window_dj.open_user_window_dj(self.root, username)
        else:
            messagebox.showerror("Hiba", "Helytelen felhasználónév vagy jelszó!")


root = tk.Tk()
app = LoginApp_DJ(root)
root.mainloop()
