class UserRepository:
    def __init__(self, connection):
        self.connection = connection

    def create_table(self) -> None:
        cursor = self.connection.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INT AUTO_INCREMENT PRIMARY KEY,
                name VARCHAR(100) NOT NULL
            )
        """)
        self.connection.commit()
        cursor.close()

    def save(self, name: str) -> None:
        cursor = self.connection.cursor()
        cursor.execute("INSERT INTO users(name) VALUES (%s)", (name,))
        self.connection.commit()
        cursor.close()

    def find_all(self):
        cursor = self.connection.cursor()
        cursor.execute("SELECT name FROM users ORDER BY id")
        rows = cursor.fetchall()
        cursor.close()
        return rows
