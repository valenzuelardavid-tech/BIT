import sqlite3
import pathlib

class Database:
    def __init__(self,database_path):
        self.database_path=database_path
        pathlib.Path(database_path).parent.mkdir(parents=True,exist_ok=True)
        self.connection=sqlite3.connect(database_path)
        self.connection.row_factory=sqlite3.Row
        self.connection.execute("PRAGMA foreign_keys=ON;")
    def close(self):
        self.connection.close()
    def execute(self,sql,params=()):
        c=self.connection.cursor(); c.execute(sql,params); self.connection.commit(); return c
    def fetchone(self,sql,params=()):
        c=self.connection.cursor(); c.execute(sql,params); return c.fetchone()
    def fetchall(self,sql,params=()):
        c=self.connection.cursor(); c.execute(sql,params); return c.fetchall()
    def execute_script(self,script):
        self.connection.executescript(script); self.connection.commit()
