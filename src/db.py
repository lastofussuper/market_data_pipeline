import sqlite3
from pathlib import Path

def get_connection(db_path: Path)->sqlite3.Connection:
    Path(db_path).parent.mkdir(parents=True,exist_ok=True)
    return sqlite3.connect(db_path)

def initialize_database(conn:sqlite3.Connection,schema_path: str='sql/schema.sql')->None:
    with open(schema_path,'r', encoding ='utf-8') as f:
        schema_sql =f.read()
    
    conn.executescript(schema_sql)
    conn.commit()