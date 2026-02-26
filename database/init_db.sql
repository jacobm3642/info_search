.load /nix/store/7g3k2aq8kqpsc32cr7habgbyfmf2wbhz-sqlite-vec-0.1.6/lib/vec0.so

DROP TABLE documents;
CREATE TABLE documents (ID INTEGER PRIMARY KEY NOT NULL, docPath TEXT NOT NULL );
INSERT INTO documents (
  docPath
) VALUES ( '/home/jacob/code/info_search/database/test.db' );
