import sqlite3

# Database se connect (agar bank.db nahi hai to automatically create ho jayegi)
conn = sqlite3.connect("bank.db")
cursor = conn.cursor()

# Accounts table
cursor.execute("""
CREATE TABLE IF NOT EXISTS accounts(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT UNIQUE,
    mobile TEXT,
    account_number TEXT UNIQUE,
    pin TEXT,
    balance REAL DEFAULT 0
)
""")

# Transactions table
cursor.execute("""
CREATE TABLE IF NOT EXISTS transactions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    account_number TEXT,
    transaction_type TEXT,
    amount REAL,
    date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")

conn.commit()
conn.close()

print("✅ Database and tables created successfully!")