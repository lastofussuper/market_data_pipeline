from datetime import datetime

from src.extract import extract_market_data
from src.transform import transform_market_data
from src.load import upsert_market_data, upsert_pipeline_run
from src.db import get_connection, initialize_database
from src.config import load_config
from src.logger import setup_logger


def run_pipeline()->None:
    config =load_config()
    logger =setup_logger(config['pipeline']['log_file'])

    ticker =config['market_data']['ticker']
    period =config['market_data']['period']
    interval =config['market_data']['interval']
    db_path =config['database']['path']

    batch_id =datetime.utcnow().strftime('%Y-%m-%d %H:%M:%S')
    run_time =batch_id

    conn =get_connection(db_path)
    initialize_database(conn)

    try:
        logger.info('starting pipeline for %s', ticker)

        df_raw =extract_market_data(ticker=ticker,period=period, interval =interval)
        logger.info('extracted %s rows' ,len(df_raw))

        df_transformed =transform_market_data(df_raw, ticker =ticker, batch_id =batch_id)
        logger.info('transformed dataset shape: %s', df_transformed.shape)

        upsert_market_data(df_transformed,conn)
        logger.info('loaded market data into database')

        upsert_pipeline_run(
            conn=conn,
            batch_id =batch_id,
            run_time =run_time,
            ticker =ticker,
            row_count =len(df_transformed),
            status ='success'
        )

        logger.info('pipeline completed successfully')

    except Exception as e:
        logger.exception('pipeline failed %s', e)
        
        upsert_pipeline_run(
            conn=conn,
            batch_id =batch_id,
            run_time =run_time,
            ticker =ticker,
            row_count =0,
            status ='failed'
        )
        raise
    finally:
        conn.close()