import sqlite3
import datetime

# TODO: INSTALL SQLITE3 MODULE
#TODO: document this file.



#passwords
#---------
#id          INTEGER  primary key
#service     TEXT
#username    TEXT
#password    TEXT   (this is encrypted)
#created_at  TEXT   (UTC zone) (YYYY-MM-DD HH:MM:SS.mmmmmm)












class DBManager:
        """Stores passwords in a db 
        \n *does NOT encrypt anything*."""
        def __init__(self, db_path: str):
               self.db_path = db_path
               self._init_db()
        
        
        def _init_db(self):
                with self.get_connection() as conn:
                        cursor = conn.cursor()
                        cursor.execute("""
                        CREATE TABLE IF NOT EXISTS passwords (
                            id INTEGER PRIMARY KEY AUTOINCREMENT,
                            service TEXT NOT NULL,
                            username TEXT NOT NULL,
                            password TEXT NOT NULL,
                            created_at TEXT NOT NULL
                        )
                        """)
        
        
        def get_connection(self) -> sqlite3.Connection:
                return sqlite3.connect(self.db_path)



        def add_password(self, service, username, encrypted_password):
                """returns the new password id"""
                with self.get_connection() as conn:
                        cursor = conn.cursor()
                        cursor.execute(
                        """
                        INSERT INTO passwords (service, username, password, created_at)
                        VALUES (?, ?, ?, ?)
                        """,
                        (
                                service,
                                username,
                                encrypted_password,
                                datetime.datetime.now(datetime.timezone.utc).isoformat(),
                        )
                )
                return cursor.lastrowid
                
        
        
        def delete_password(self, entry_id):
                with self.get_connection() as conn:
                        cursor = conn.cursor()
                        print(f"ENTRY ID: {type(entry_id)}")
                        cursor.execute(
                                "DELETE FROM passwords WHERE id = ?",
                                (str(entry_id))
                        )
        

        def update_password(self, entry_id, new_encrypted_password):
                with self.get_connection() as conn:
                        cursor = conn.cursor()
                        cursor.execute(
                                """
                                UPDATE passwords
                                SET password = ?
                                WHERE id = ?
                                """,
                                (new_encrypted_password, entry_id)
                        )
        

        def get_all_passwords(self):
                """returns all passwords in the next format:\n
                > `[(1, "gmail", "username@gmail.com", "<encrypted>", "2025-01-01T12:00:00"),
                >   (2, "github", "username", "<encrypted>", "2025-01-02T09:30:00")]`"""
                with self.get_connection() as conn:
                        cursor = conn.cursor()
                        cursor.execute("""
                                SELECT id, service, username, password, created_at
                                FROM passwords
                                ORDER BY service COLLATE NOCASE
                        """)
                        return cursor.fetchall()
        


        def search_passwords(self, query):
                """returns only passwords that have `query` in their sevice name.\n
                        >i.e: `query` = "git" \n
                        >results: "github", "gitlab".
                        """
                with self.get_connection() as conn:
                        cursor = conn.cursor()
                        cursor.execute(
                                """
                                SELECT id, service, username, password, created_at
                                FROM passwords
                                WHERE service LIKE ?
                                ORDER BY service COLLATE NOCASE
                                """,
                                (f"%{query}%",)
                        )
                        return cursor.fetchall()




        def get_password_by_id(self, entry_id):
                with self.get_connection() as conn:
                        cursor = conn.cursor()
                        cursor.execute(
                                """
                                SELECT id, service, username, password, created_at
                                FROM passwords
                                WHERE id = ?
                                """,
                                (entry_id,)
                        )
                        return cursor.fetchone()
        


