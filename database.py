
import sqlite3

def connect_database():
    return sqlite3.connect("tasks.db")


def create_table():
    connection = connect_database()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY,
            title TEXT NOT NULL,
            completed INTEGER DEFAULT 0,
            priority TEXT DEFAULT 'medium'
        )
    """)

    connection.commit()
    connection.close()


def save_tasks(tasks):
    connection = connect_database()
    cursor = connection.cursor()

    cursor.execute("DELETE FROM tasks")

    for task in tasks:
        cursor.execute("""
            INSERT INTO tasks (id, title, completed, priority)
            VALUES (?, ?, ?, ?)
        """, (
            task["id"],
            task["title"],
            int(task["completed"]),
            task.get("priority", "medium")
        ))

    connection.commit()
    connection.close()


def load_tasks():
    connection = connect_database()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM tasks")
    rows = cursor.fetchall()

    tasks = []

    for row in rows:
        tasks.append({
            "id": row[0],
            "title": row[1],
            "completed": bool(row[2]),
            "priority": row[3]
        })

    connection.close()
    return tasks
