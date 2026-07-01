import sqlite3

conn = sqlite3.connect(":memory:")
cur = conn.cursor()

# Create accounts table
cur.execute("""
CREATE TABLE accounts(
    account_no INTEGER PRIMARY KEY,
    name TEXT,
    balance INTEGER
)
""")

# Sample data
cur.executemany(
    "INSERT INTO accounts VALUES (?, ?, ?)",
    [
        (101, "Alice", 5000),
        (102, "Bob", 3000)
    ]
)
conn.commit()

# 1. Start a transaction and insert a record
print("\n1. Start Transaction & Insert Record")
conn.execute("BEGIN")
cur.execute("INSERT INTO accounts VALUES (103, 'Charlie', 4000)")
conn.rollback()   # 2. Rollback changes

print("\n2. After Rollback")
cur.execute("SELECT * FROM accounts")
print(cur.fetchall())

# 3. Commit a valid transaction
print("\n3. Commit Valid Transaction")
conn.execute("BEGIN")
cur.execute("INSERT INTO accounts VALUES (103, 'Charlie', 4000)")
conn.commit()

cur.execute("SELECT * FROM accounts")
print(cur.fetchall())

# 4. Money transfer using transaction
print("\n4. Transfer ₹1000 from Alice to Bob")
conn.execute("BEGIN")

cur.execute("UPDATE accounts SET balance = balance - 1000 WHERE account_no = 101")
cur.execute("UPDATE accounts SET balance = balance + 1000 WHERE account_no = 102")

conn.commit()

cur.execute("SELECT * FROM accounts")
for row in cur.fetchall():
    print(row)

conn.close()
