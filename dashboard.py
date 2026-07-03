import customtkinter as ctk
import sqlite3
from tkinter import messagebox
from transaction import open_transactions
from change_pin import open_change_pin
from admin import open_admin


def open_dashboard(parent, account, name):

    dashboard = ctk.CTkToplevel(parent)
    dashboard.title("Purple Bank Dashboard")
    dashboard.geometry("800x600")
    dashboard.resizable(False, False)
    dashboard.configure(fg_color="#F3E8FF")

    # ---------------- Title ---------------- #

    title = ctk.CTkLabel(
        dashboard,
        text=f"Welcome, {name}",
        font=("Arial", 28, "bold"),
        text_color="#6B21A8"
    )
    title.pack(pady=20)

    account_label = ctk.CTkLabel(
        dashboard,
        text=f"Account Number : {account}",
        font=("Arial", 18)
    )
    account_label.pack()

    balance_label = ctk.CTkLabel(
        dashboard,
        text="Balance : ₹0",
        font=("Arial", 24, "bold"),
        text_color="green"
    )
    balance_label.pack(pady=15)

    # ---------------- Refresh Balance ---------------- #

    def refresh_balance():

        conn = sqlite3.connect("bank.db")
        cursor = conn.cursor()

        cursor.execute(
            "SELECT balance FROM accounts WHERE account_number=?",
            (account,)
        )

        result = cursor.fetchone()

        conn.close()

        if result:
            balance_label.configure(
                text=f"Balance : ₹{result[0]}"
            )

    refresh_balance()

    # ---------------- Amount Entry ---------------- #

    amount_entry = ctk.CTkEntry(
        dashboard,
        width=250,
        height=40,
        placeholder_text="Enter Amount"
    )

    amount_entry.pack(pady=15)

    # ---------------- Deposit ---------------- #

    def deposit():

        amount = amount_entry.get().strip()

        if amount == "":
            messagebox.showerror("Error", "Enter Amount")
            return

        try:
            amount = float(amount)
        except:
            messagebox.showerror("Error", "Invalid Amount")
            return

        conn = sqlite3.connect("bank.db")
        cursor = conn.cursor()

        cursor.execute(
            """
            UPDATE accounts
            SET balance = balance + ?
            WHERE account_number=?
            """,
            (amount, account)
        )

        cursor.execute(
            """
            INSERT INTO transactions
            (account_number,transaction_type,amount)
            VALUES(?,?,?)
            """,
            (account, "Deposit", amount)
        )

        conn.commit()
        conn.close()

        refresh_balance()

        amount_entry.delete(0, "end")

        messagebox.showinfo(
            "Success",
            "Money Deposited Successfully"
        )
        # ---------------- Withdraw ---------------- #

    def withdraw():

        amount = amount_entry.get().strip()

        if amount == "":
            messagebox.showerror("Error", "Enter Amount")
            return

        try:
            amount = float(amount)
        except ValueError:
            messagebox.showerror("Error", "Invalid Amount")
            return

        conn = sqlite3.connect("bank.db")
        cursor = conn.cursor()

        cursor.execute(
            "SELECT balance FROM accounts WHERE account_number=?",
            (account,)
        )

        result = cursor.fetchone()

        if not result:
            conn.close()
            messagebox.showerror("Error", "Account not found")
            return

        current_balance = result[0]

        if amount > current_balance:
            conn.close()
            messagebox.showerror("Error", "Insufficient Balance")
            return

        cursor.execute(
            """
            UPDATE accounts
            SET balance = balance - ?
            WHERE account_number=?
            """,
            (amount, account)
        )

        cursor.execute(
            """
            INSERT INTO transactions
            (account_number, transaction_type, amount)
            VALUES (?, ?, ?)
            """,
            (account, "Withdraw", amount)
        )

        conn.commit()
        conn.close()

        refresh_balance()
        amount_entry.delete(0, "end")

        messagebox.showinfo(
            "Success",
            "Money Withdrawn Successfully"
        )

    # ---------------- Buttons ---------------- #

    deposit_btn = ctk.CTkButton(
        dashboard,
        text="💰 Deposit",
        width=220,
        height=45,
        fg_color="#7E22CE",
        hover_color="#6B21A8",
        command=deposit
    )
    deposit_btn.pack(pady=10)

    withdraw_btn = ctk.CTkButton(
        dashboard,
        text="💸 Withdraw",
        width=220,
        height=45,
        fg_color="#9333EA",
        hover_color="#7E22CE",
        command=withdraw
    )
    withdraw_btn.pack(pady=10)

    history_btn = ctk.CTkButton(
    dashboard,
    text="📜 Transaction History",
    width=220,
    height=45,
    fg_color="#6D28D9",
    hover_color="#5B21B6",
    command=lambda: open_transactions(dashboard, account)
)

    history_btn.pack(pady=10)
    
    
    change_pin_btn = ctk.CTkButton(
    dashboard,
    text="🔐 Change PIN",
    width=220,
    height=45,
    fg_color="#8B5CF6",
    hover_color="#6D28D9",
    command=lambda: open_change_pin(dashboard, account)
)

    change_pin_btn.pack(pady=10)


    admin_btn = ctk.CTkButton(
    dashboard,
    text="👨‍💼 Admin Panel",
    width=220,
    height=45,
    fg_color="#4C1D95",
    hover_color="#5B21B6",
    command=lambda: open_admin(dashboard)
)

    admin_btn.pack(pady=10)
    
    logout_btn = ctk.CTkButton(
        dashboard,
        text="🚪 Logout",
        width=220,
        height=45,
        fg_color="#DC2626",
        hover_color="#B91C1C",
        command=dashboard.destroy
    )
    logout_btn.pack(pady=20)

    dashboard.grab_set()