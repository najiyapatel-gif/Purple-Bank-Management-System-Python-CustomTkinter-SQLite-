import customtkinter as ctk
from tkinter import messagebox
import sqlite3

def open_register(parent):

    window = ctk.CTkToplevel(parent)
    window.title("Create Account")
    window.geometry("500x650")
    window.resizable(False, False)
    window.configure(fg_color="#F3E8FF")

    title = ctk.CTkLabel(
        window,
        text="🏦 Create New Account",
        font=("Arial", 26, "bold"),
        text_color="#6B21A8"
    )
    title.pack(pady=20)

    # Name
    ctk.CTkLabel(window, text="Full Name").pack(anchor="w", padx=40)
    name_entry = ctk.CTkEntry(window, width=400, height=40)
    name_entry.pack(pady=8)

    # Email
    ctk.CTkLabel(window, text="Email").pack(anchor="w", padx=40)
    email_entry = ctk.CTkEntry(window, width=400, height=40)
    email_entry.pack(pady=8)

    # Mobile
    ctk.CTkLabel(window, text="Mobile Number").pack(anchor="w", padx=40)
    mobile_entry = ctk.CTkEntry(window, width=400, height=40)
    mobile_entry.pack(pady=8)

    # PIN
    ctk.CTkLabel(window, text="4 Digit PIN").pack(anchor="w", padx=40)
    pin_entry = ctk.CTkEntry(window, width=400, height=40, show="*")
    pin_entry.pack(pady=8)

    # Balance
    ctk.CTkLabel(window, text="Initial Balance").pack(anchor="w", padx=40)
    balance_entry = ctk.CTkEntry(window, width=400, height=40)
    balance_entry.pack(pady=8)

    def create_account():
        name = name_entry.get().strip()
        email = email_entry.get().strip()
        mobile = mobile_entry.get().strip()
        pin = pin_entry.get().strip()
        balance = balance_entry.get().strip()

        # Validation
        if not name or not email or not mobile or not pin or not balance:
            messagebox.showerror("Error", "Please fill all fields.")
            return

        if len(pin) != 4 or not pin.isdigit():
            messagebox.showerror("Error", "PIN must be exactly 4 digits.")
            return

        if len(mobile) != 10 or not mobile.isdigit():
            messagebox.showerror("Error", "Enter a valid 10-digit mobile number.")
            return

        try:
            balance = float(balance)
        except ValueError:
            messagebox.showerror("Error", "Balance must be a number.")
            return

        conn = sqlite3.connect("bank.db")
        cursor = conn.cursor()

        # Check if email already exists
        cursor.execute(
            "SELECT id FROM accounts WHERE email = ?",
            (email,)
        )

        if cursor.fetchone():
            messagebox.showerror("Error", "Email already registered.")
            conn.close()
            return

        # Generate Account Number
        cursor.execute(
            "SELECT account_number FROM accounts ORDER BY id DESC LIMIT 1"
        )

        last = cursor.fetchone()

        if last:
            number = int(last[0][3:])
            account_number = f"ACC{number + 1}"
        else:
            account_number = "ACC1001"

        # Insert Account
        cursor.execute("""
            INSERT INTO accounts
            (name, email, mobile, account_number, pin, balance)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            name,
            email,
            mobile,
            account_number,
            pin,
            balance
        ))

        conn.commit()
        conn.close()

        messagebox.showinfo(
            "Success",
            f"Account Created Successfully!\n\n"
            f"Account Number: {account_number}"
        )

        window.destroy()

    create_btn = ctk.CTkButton(
        window,
        text="Create Account",
        width=220,
        height=45,
        fg_color="#7E22CE",
        hover_color="#6B21A8",
        command=create_account
    )
    create_btn.pack(pady=30)