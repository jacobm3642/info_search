DROP TABLE documents;
CREATE TABLE documents (ID INTEGER PRIMARY KEY NOT NULL, docPath TEXT NOT NULL );
INSERT INTO documents (
  docPath
) VALUES ( '/home/jacob/code/info_search/database/test.db' );
