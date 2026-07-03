import customtkinter as ctk
from tkinter import ttk
import sqlite3


def open_transactions(parent, account):

    window = ctk.CTkToplevel(parent)

    window.title("Transaction History")

    window.geometry("750x500")

    window.configure(fg_color="#F3E8FF")

    title = ctk.CTkLabel(
        window,
        text="📜 Transaction History",
        font=("Arial",24,"bold"),
        text_color="#6B21A8"
    )

    title.pack(pady=20)

    columns = ("Date", "Type", "Amount")

    tree = ttk.Treeview(
        window,
        columns=columns,
        show="headings",
        height=15
    )

    tree.heading("Date", text="Date & Time")
    tree.heading("Type", text="Transaction")
    tree.heading("Amount", text="Amount")

    tree.column("Date", width=250)
    tree.column("Type", width=180)
    tree.column("Amount", width=150)

    tree.pack(fill="both", expand=True, padx=20, pady=20)

    conn = sqlite3.connect("bank.db")

    cursor = conn.cursor()

    cursor.execute("""
        SELECT date,
               transaction_type,
               amount
        FROM transactions
        WHERE account_number=?
        ORDER BY id DESC
    """,(account,))

    rows = cursor.fetchall()

    conn.close()

    for row in rows:

        tree.insert(
            "",
            "end",
            values=row
        )
        close_btn = ctk.CTkButton(
        window,
        text="Close",
        width=180,
        height=40,
        fg_color="#7E22CE",
        hover_color="#6B21A8",
        command=window.destroy
    )

    close_btn.pack(pady=15)

    window.grab_set()