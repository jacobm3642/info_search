.load /nix/store/7g3k2aq8kqpsc32cr7habgbyfmf2wbhz-sqlite-vec-0.1.6/lib/vec0.so

DROP TABLE documents;
CREATE TABLE documents (ID INTEGER PRIMARY KEY, docName TEXT UNIQUE, docText TEXT);

DROP TABLE documents_embedings;
CREATE VIRTUAL TABLE documents_embedings USING vec0(
    sample_embedding float[384]
);
