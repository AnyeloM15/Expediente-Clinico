import sqlite3

class ContactManager:
    def __init__(self) -> None:
        self.connection = sqlite3.connect('datos.db', check_same_thread=False)
        self.create_table()

    def create_table(self) -> None:
        query = """
        CREATE TABLE IF NOT EXISTS datos (
            ID INTEGER PRIMARY KEY AUTOINCREMENT,
            NOMBRE TEXT NOT NULL,
            EDAD INTEGER,
            CORREO TEXT,
            TELEFONO INTEGER
        )
        """
        self.connection.execute(query)
        self.connection.commit()

    def add_contact(self, name: str, email: str, phone: int, age: int) -> None:
        
        query = "INSERT INTO datos (NOMBRE, EDAD, CORREO, TELEFONO) VALUES (?, ?, ?, ?)"

        self.connection.execute(query, (name, age, email, phone))
        self.connection.commit()

    def get_contacts(self) -> list:
        cursor = self.connection.cursor()
        query = "SELECT * FROM datos"
        cursor.execute(query)
        contacts = cursor.fetchall()
        cursor.close()
        return contacts

    def delete_contact(self, name: str) -> None:
        query = "DELETE FROM datos WHERE NOMBRE = ?"
        self.connection.execute(query, (name,))
        self.connection.commit()

    def update_contact(self, name: str, email: str, phone: int, age: int) -> None:
        query = "UPDATE datos SET EDAD = ?, CORREO = ?, TELEFONO = ? WHERE NOMBRE = ?"
        self.connection.execute(query, (age, email, phone, name))
        self.connection.commit()

    def close_connection(self):
        self.connection.close()
