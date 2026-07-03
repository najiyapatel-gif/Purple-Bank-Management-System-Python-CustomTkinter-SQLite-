import customtkinter as ctk
from tkinter import ttk, messagebox
import sqlite3


def open_admin(parent):

    window = ctk.CTkToplevel(parent)
    window.title("Admin Panel")
    window.geometry("900x600")
    window.configure(fg_color="#F3E8FF")

    # ---------------- Title ---------------- #

    title = ctk.CTkLabel(
        window,
        text="👨‍💼 Purple Bank Admin Panel",
        font=("Arial", 28, "bold"),
        text_color="#6B21A8"
    )
    title.pack(pady=15)

    # ---------------- Stats ---------------- #

    total_customer = ctk.CTkLabel(
        window,
        text="Total Customers : 0",
        font=("Arial", 18, "bold")
    )
    total_customer.pack()

    total_balance = ctk.CTkLabel(
        window,
        text="Total Bank Balance : ₹0",
        font=("Arial", 18, "bold")
    )
    total_balance.pack(pady=5)

    # ---------------- Table ---------------- #

    columns = ("Account", "Name", "Email", "Mobile", "Balance")

    tree = ttk.Treeview(
        window,
        columns=columns,
        show="headings",
        height=18
    )

    for col in columns:
        tree.heading(col, text=col)
        tree.column(col, width=160)

    tree.pack(fill="both", expand=True, padx=20, pady=20)

    # ---------------- Load Data ---------------- #

    def load_data():

        for row in tree.get_children():
            tree.delete(row)

        conn = sqlite3.connect("bank.db")
        cursor = conn.cursor()

        cursor.execute("""
            SELECT account_number, name, email, mobile, balance
            FROM accounts
        """)

        rows = cursor.fetchall()

        for row in rows:
            tree.insert("", "end", values=row)

        cursor.execute("SELECT COUNT(*) FROM accounts")
        customers = cursor.fetchone()[0]

        cursor.execute("SELECT SUM(balance) FROM accounts")
        total = cursor.fetchone()[0]

        conn.close()

        if total is None:
            total = 0

        total_customer.configure(text=f"Total Customers : {customers}")
        total_balance.configure(text=f"Total Bank Balance : ₹{total}")

    load_data()

        # ---------------- Delete Customer ---------------- #

    def delete_customer():

        selected = tree.focus()

        if not selected:
            messagebox.showerror("Error", "Please select a customer")
            return

        values = tree.item(selected)["values"]
        account = values[0]

        confirm = messagebox.askyesno(
            "Confirm Delete",
            f"Delete account {account}?"
        )

        if not confirm:
            return

        conn = sqlite3.connect("bank.db")
        cursor = conn.cursor()

        cursor.execute(
            "DELETE FROM accounts WHERE account_number=?",
            (account,)
        )

        conn.commit()
        conn.close()

        messagebox.showinfo("Success", "Customer Deleted")

        load_data()

    # ---------------- Button ---------------- #

    delete_btn = ctk.CTkButton(
        window,
        text="❌ Delete Customer",
        width=220,
        height=40,
        fg_color="red",
        hover_color="#B91C1C",
        command=delete_customer
    )

    delete_btn.pack(pady=10)

    window.grab_set()