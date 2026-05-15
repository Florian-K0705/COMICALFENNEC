import sqlite3

class Database:
    def __init__(self):
        pass  

    def add_new_user(self, username: str):
        raise NotImplementedError    

    def add_new_entry(self, username: str, date: str, watervolume: float):
        raise NotImplementedError


class SQLiteDatabase(Database):

    def __init__(self, file_path):
        super().__init__()

        self.db_path = file_path

        with sqlite3.connect(self.db_path) as conn:
            # Create the user-table
            conn.execute("CREATE TABLE IF NOT EXISTS user(userID INTEGER PRIMARY KEY AUTOINCREMENT, username TEXT UNIQUE NOT NULL);")
            # Create entry-table
            conn.execute("CREATE TABLE IF NOT EXISTS entry(entryID INTEGER PRIMARY KEY AUTOINCREMENT, userID INTEGER NOT NULL, entrydatetime TEXT NOT NULL, watervolume REAL NOT NULL, FOREIGN KEY (userID) REFERENCES user (userID), UNIQUE(userID, entrydatetime));")
            
    def add_new_user(self, username: str):
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute("INSERT INTO user(username) VALUES(?)", ( username, ))
            conn.commit()
        # TODO correct json return and try catch for case of exception 


    def add_new_entry(self, username: str, watervolume: float):
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute("INSERT INTO entry(userID, entrydatetime, watervolume) SELECT userID, datetime('now'), ? FROM user WHERE username = ?", ( watervolume, username ))
            conn.commit()

        # TODO correct json return and try catch for case of exception