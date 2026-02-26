import sqlite3

class DB_layer:
    def __init__(self, path):
        self.db_path = path
        self.state = False
        self._connection = None 
        self._cursor = None
        self._connect_to_db()

    def __str__(self):
        return f"Current db: {self.db_path}\nUp: {self.state}"

    def _connect_to_db(self):
        self._connection = sqlite3.connect(self.db_path)
        self._cursor = self._connection.cursor()
        self.state = True
        
    def _close_connection(self):
        self._connection.close()
        self._connection = None
        self._cursor = None
        self.state = False

    def exacute_arbitrary_query(self, query):
        print("exacute_arbitrary_query called THIS SHOULD ONLY BE CALLED BY HARD CODED VALUES NO USER DATA")
        pass

