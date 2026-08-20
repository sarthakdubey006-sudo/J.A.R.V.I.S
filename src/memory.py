import sqlite3


class Memory:
    def __init__(self):
        self.connection = sqlite3.connect("memory.db")

        self.cursor = self.connection.cursor()

        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS memories (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            content TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )

        """)

        self.connection.commit()
    def save(self, content):
        self.cursor.execute(
            "INSERT INTO memories (content) Values (?)",
            (content,)
        )

        self.connection.commit()
    def get_memories(self):
        self.cursor.execute(
            "SELECT id, content, created_at FROM memories ORDER BY id"
        )

        return self.cursor.fetchall()
    def delete(self, memory_id):
        self.cursor.execute(
            "DELETE FROM memories WHERE id = ?",
            (memory_id,)
        )

        self.connection.commit() 
    def search(self, keyword):
        self.cursor.execute(
            "SELECT id, content, created_at FROM memories WHERE content LIKE ? ORDER BY id",
            (f"%{keyword}%",)
        )

        return self.cursor.fetchall()   
        