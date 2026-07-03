import customtkinter as ctk
from tkinter import messagebox
import sqlite3
from dashboard import open_dashboard


def open_login(parent):

    window = ctk.CTkToplevel(parent)
    window.title("Customer Login")
    window.geometry("450x350")
    window.resizable(False, False)
    window.configure(fg_color="#F3E8FF")

    title = ctk.CTkLabel(
        window,
        text="🔐 Customer Login",
        font=("Arial", 24, "bold"),
        text_color="#6B21A8"
    )
    title.pack(pady=20)

    ctk.CTkLabel(window, text="Account Number").pack(anchor="w", padx=40)

    account_entry = ctk.CTkEntry(window, width=350)
    account_entry.pack(pady=8)

    ctk.CTkLabel(window, text="PIN").pack(anchor="w", padx=40)

    pin_entry = ctk.CTkEntry(window, width=350, show="*")
    pin_entry.pack(pady=8)

    def login():

        account = account_entry.get().strip()
        pin = pin_entry.get().strip()

        conn = sqlite3.connect("bank.db")
        cursor = conn.cursor()

        cursor.execute(
            """
            SELECT name,balance
            FROM accounts
            WHERE account_number=? AND pin=?
            """,
            (account, pin)
        )

        user = cursor.fetchone()

        conn.close()

        if user:

            messagebox.showinfo(
                "Success",
                "Login Successful"
            )

            window.destroy()

            open_dashboard(parent, account, user[0])

        else:

            messagebox.showerror(
                "Error",
                "Invalid Account Number or PIN"
            )

    login_btn = ctk.CTkButton(
        window,
        text="Login",
        width=220,
        height=40,
        fg_color="#7E22CE",
        hover_color="#6B21A8",
        command=login
    )

    login_btn.pack(pady=25)