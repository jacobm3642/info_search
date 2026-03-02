import sqlite3
from datahandler import embeding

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
        self._connection = sqlite3.connect(self.db_path, check_same_thread=False)

        self._connection.enable_load_extension(True)
    
        try:
            self._connection.load_extension("/nix/store/7g3k2aq8kqpsc32cr7habgbyfmf2wbhz-sqlite-vec-0.1.6/lib/vec0.so")
        except sqlite3.OperationalError as e:
            print(f"Failed to load sqlite-vec extension: {e}")
        finally:
            self._connection.enable_load_extension(False)

        self._cursor = self._connection.cursor()
        self.state = True
        
    def _close_connection(self):
        self._connection.close()
        self._connection = None
        self._cursor = None
        self.state = False

    def exacute_arbitrary_query(self, query):
        print("exacute_arbitrary_query called THIS SHOULD ONLY BE CALLED BY HARD CODED VALUES NO USER DATA")
        res = self._cursor.execute(query)
        return res

    def insert_document_embedding(self, doc_path, content):
        if not self.state:
            raise RuntimeError("Database connection not active")

        try:
            embeddings_generator = embeding.generate_embedding([content])
            _, embedding_vector = next(embeddings_generator)

            doc_cursor = self._cursor.execute(
                "INSERT INTO documents (docPath) VALUES (?)", 
                (doc_path,)
                )
            doc_id = doc_cursor.lastrowid

            embedding_list = embedding_vector.tolist()

            self._cursor.execute(
                "INSERT INTO documents_embedings (rowid, sample_embedding) VALUES (?, ?)",
                (doc_id, str(embedding_list))
                )

            self._connection.commit()
            return doc_id

        except Exception as e:
            self._connection.rollback()
            raise RuntimeError(f"Failed to insert embedding: {e}")

    def knn_search(self, query_text, k=5):
        if not self.state:
            raise RuntimeError("Database connection not active")

        try:
            embeddings_generator = embeding.generate_embedding([query_text])
            _, query_embedding = next(embeddings_generator)

            query_vector = query_embedding.tolist()

            self._cursor.execute("""
                SELECT de.rowid, d.docPath, distance
                FROM documents_embedings de
                JOIN documents d ON d.ID = de.rowid
                WHERE de.sample_embedding MATCH ? AND k = ?
                ORDER BY distance
            """, (str(query_vector), k))

            return self._cursor.fetchall()

        except Exception as e:
            raise RuntimeError(f"KNN search failed: {e}")

def read_file_with_paths(path):
    with open(path, 'r') as f:
        content = f.read()
    content = content.split("\n")
    flat = []
    for i, line in enumerate(content):
        line = line.split('\t')
        if len(line) == 2:
            first_word = line[1].split()[0] if line[1].strip() else f"doc_{i}"
            flat.append((first_word, line[1]))
    return flat
