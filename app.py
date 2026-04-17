import sqlite3

def get_user(user_input):
    conn = sqlite3.connect("users.db")
    query = "SELECT * FROM users WHERE id=" + user_input  # SQL Injection
    return conn.execute(query)

user_input = input("Enter:")
eval(user_input)  # RCE vulnerability