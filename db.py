import sqlite3


def find_user(name):
    conn = sqlite3.connect("app.db")
    sql = "SELECT * FROM users WHERE name = '" + name + "'"
    return conn.execute(sql).fetchall()
print("debug:", name)
