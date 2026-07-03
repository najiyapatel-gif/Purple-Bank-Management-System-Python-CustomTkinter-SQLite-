import customtkinter as ctk
from tkinter import messagebox
import sqlite3


def open_change_pin(parent, account):

    window = ctk.CTkToplevel(parent)
    window.title("Change PIN")
    window.geometry("420x400")
    window.resizable(False, False)
    window.configure(fg_color="#F3E8FF")

    ctk.CTkLabel(
        window,
        text="🔐 Change PIN",
        font=("Arial",24,"bold"),
        text_color="#6B21A8"
    ).pack(pady=20)

    old_pin = ctk.CTkEntry(
        window,
        width=280,
        placeholder_text="Old PIN",
        show="*"
    )

    old_pin.pack(pady=10)

    new_pin = ctk.CTkEntry(
        window,
        width=280,
        placeholder_text="New PIN",
        show="*"
    )

    new_pin.pack(pady=10)

    confirm_pin = ctk.CTkEntry(
        window,
        width=280,
        placeholder_text="Confirm PIN",
        show="*"
    )

    confirm_pin.pack(pady=10)

    def update_pin():

        old = old_pin.get().strip()
        new = new_pin.get().strip()
        confirm = confirm_pin.get().strip()

        if old == "" or new == "" or confirm == "":
            messagebox.showerror("Error","Fill all fields")
            return

        if len(new)!=4 or not new.isdigit():
            messagebox.showerror("Error","PIN must be 4 digits")
            return

        if new!=confirm:
            messagebox.showerror("Error","PIN does not match")
            return

        conn=sqlite3.connect("bank.db")
        cursor=conn.cursor()

        cursor.execute(
            "SELECT pin FROM accounts WHERE account_number=?",
            (account,)
        )

        data=cursor.fetchone()

        if not data:
            conn.close()
            messagebox.showerror("Error","Account not found")
            return

        if data[0]!=old:
            conn.close()
            messagebox.showerror("Error","Old PIN is incorrect")
            return

        cursor.execute(
            """
            UPDATE accounts
            SET pin=?
            WHERE account_number=?
            """,
            (new,account)
        )

        conn.commit()
        conn.close()

        messagebox.showinfo(
            "Success",
            "PIN Changed Successfully"
        )

        window.destroy()

    ctk.CTkButton(
        window,
        text="Update PIN",
        width=220,
        fg_color="#7E22CE",
        hover_color="#6B21A8",
        command=update_pin
    ).pack(pady=25)