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
    def search(self, query):
        stopwords = {
            "what", "who", "is", "my", "the", "a", "an",
            "do", "you", "know", "about", "me", "tell",
            "can", "remember", "that", "please"
        }

        words = query.lower().split()

        keywords = [
            word.strip(".,?!")
            for word in words
            if word.strip(".,?!") not in stopwords
        ]

        if not keywords:
            return []

        self.cursor.execute(
        "       SELECT id, content, created_at FROM memories ORDER BY id"
        )

        memories = self.cursor.fetchall()

        results = []

        for memory in memories:
            content = memory[1].lower()

            score = sum(
                1 for keyword in keywords
                if keyword in content
            )

            if score > 0:
                results.append((score, memory))

        results.sort(reverse=True, key=lambda x: x[0])

        return [memory for score, memory in results[:5]]
        