import sqlite3

def create_account():
    
    conn = sqlite3.connect("bank.db")
    cursor = conn.cursor()

    # User Input
    name = input("Enter Your Name: ")

    pin = input("Enter 4-digit PIN: ")

    if len(pin) != 4 or not pin.isdigit():
        print("❌ PIN must be exactly 4 digits.")
        conn.close()
        return

    # Last account number check
    cursor.execute("SELECT account_number FROM accounts ORDER BY id DESC LIMIT 1")
    last_account = cursor.fetchone()

    if last_account:
        last_number = int(last_account[0][3:])   # ACC1001 -> 1001
        new_account = f"ACC{last_number + 1}"
    else:
        new_account = "ACC1001"

    # Insert into database
    cursor.execute("""
        INSERT INTO accounts(name, account_number, pin, balance)
        VALUES (?, ?, ?, ?)
    """, (name, new_account, pin, 0))

    conn.commit()

    print("\n🎉 Account Created Successfully!")
    print("Account Number:", new_account)
    print("Balance: ₹0")

    conn.close()

def login():
    

    conn = sqlite3.connect("bank.db")
    cursor = conn.cursor()

    account_number = input("Enter Account Number: ")
    pin = input("Enter PIN: ")

    cursor.execute("""
        SELECT * FROM accounts
        WHERE account_number = ? AND pin = ?
    """, (account_number, pin))

    user = cursor.fetchone()

    if user:
        print("\n✅ Login Successful!")
        print(f"Welcome, {user[1]}")
        print(f"Your Balance: ₹{user[4]}")
    else:
        print("\n❌ Invalid Account Number or PIN")

    conn.close()


    