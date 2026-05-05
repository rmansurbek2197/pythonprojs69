import os
import sqlite3
from sqlite3 import Error

class DataMigrationTool:
    def __init__(self, db_path):
        self.db_path = db_path
        self.conn = None

    def connect_to_db(self):
        try:
            self.conn = sqlite3.connect(self.db_path)
        except Error as e:
            print(e)

    def create_table(self, table_name, columns):
        query = f"CREATE TABLE IF NOT EXISTS {table_name} ("
        for column in columns:
            query += f"{column['name']} {column['type']}, "
        query = query[:-2] + ");"
        self.conn.execute(query)

    def insert_data(self, table_name, data):
        query = f"INSERT INTO {table_name} VALUES ("
        for value in data:
            query += f"'{value}', "
        query = query[:-2] + ");"
        self.conn.execute(query)
        self.conn.commit()

    def migrate_data(self, source_table, target_table):
        query = f"SELECT * FROM {source_table}"
        cursor = self.conn.execute(query)
        rows = cursor.fetchall()
        for row in rows:
            self.insert_data(target_table, row)

    def close_connection(self):
        if self.conn:
            self.conn.close()

def main():
    db_path = "data.db"
    tool = DataMigrationTool(db_path)
    tool.connect_to_db()
    columns = [
        {"name": "id", "type": "INTEGER"},
        {"name": "name", "type": "TEXT"},
        {"name": "age", "type": "INTEGER"}
    ]
    tool.create_table("users", columns)
    data = ["1", "John Doe", "30"]
    tool.insert_data("users", data)
    tool.migrate_data("users", "users_copy")
    tool.close_connection()

if __name__ == "__main__":
    main()