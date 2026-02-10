import sqlite3
conn = sqlite3.connect("users.db")
cursor = conn.cursor()
cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL,
    age INTEGER
)
""")

print("Table created successfully.")
def insert_user(name, email, age):
    cursor.execute(
        "INSERT INTO users (name, email, age) VALUES (?, ?, ?)",
        (name, email, age)
    )
    conn.commit()
    print("User inserted successfully.")
def fetch_users():
    cursor.execute("SELECT * FROM users")
    rows = cursor.fetchall()
    print("\nUser Records:")
    print("-" * 40)
    for row in rows:
        print(f"ID: {row[0]}, Name: {row[1]}, Email: {row[2]}, Age: {row[3]}")
def update_user_age(user_id, new_age):
    cursor.execute(
        "UPDATE users SET age = ? WHERE id = ?",
        (new_age, user_id)
    )
    conn.commit()
    print("User updated successfully.")
def delete_user(user_id):
    cursor.execute(
        "DELETE FROM users WHERE id = ?",
        (user_id,)
    )
    conn.commit()
    print("User deleted successfully.")
insert_user("Varun", "varun@gmail.com", 22)
insert_user("Amit", "amit@gmail.com", 24)

fetch_users()

update_user_age(1, 23)
fetch_users()

delete_user(2)
fetch_users()
conn.close()
print("\nDatabase connection closed.")
