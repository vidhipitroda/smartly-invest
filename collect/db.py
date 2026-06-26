import sqlite3
from typing import Dict, Any

DB_PATH = "collect.db"

def init_db(path: str = DB_PATH):
    conn = sqlite3.connect(path)
    cur = conn.cursor()
    cur.execute('''
    CREATE TABLE IF NOT EXISTS works (
        id TEXT PRIMARY KEY,
        title TEXT,
        authors TEXT,
        doi TEXT,
        arxiv_id TEXT,
        abstract TEXT,
        year INTEGER,
        pdf_url TEXT,
        source TEXT,
        raw_json TEXT
    )
    ''')
    conn.commit()
    return conn

def upsert_work(conn: sqlite3.Connection, work: Dict[str, Any]):
    cur = conn.cursor()
    cur.execute('''
    INSERT OR REPLACE INTO works (id, title, authors, doi, arxiv_id, abstract, year, pdf_url, source, raw_json)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    ''', (
        work.get('id'),
        work.get('title'),
        work.get('authors'),
        work.get('doi'),
        work.get('arxiv_id'),
        work.get('abstract'),
        work.get('year'),
        work.get('pdf_url'),
        work.get('source'),
        work.get('raw_json'),
    ))
    conn.commit()
