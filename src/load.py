import sqlite3
import pandas as pd


def upsert_market_data(df: pd.DataFrame, conn: sqlite3.Connection)->None:
    sql ="""
    INSERT OR REPLACE INTO market_prices (
    date,ticker,open,high,low,close,volume,daily_return,ma_5,batch_id,ingestion_time)
    VALUES(?,?,?,?,?,?,?,?,?,?,?)
    """
    rows =list(df.itertuples(index = False, name =None))
    conn.executemany(sql,rows)
    conn.commit()

def upsert_pipeline_run(conn: sqlite3.Connection, batch_id: str, run_time: str,ticker:str, row_count:int,status:str)->None:
    sql ="""
    INSERT OR REPLACE INTO pipeline_run (
    batch_id,run_time,ticker,row_count,status)
    VALUES (?,?,?,?,?)
    """

    conn.execute(sql,(batch_id,run_time,ticker,row_count,status))
    conn.commit()