import pandas as pd 
import yfinance as yf 

def extract_market_data(ticker: str, period: str, interval:str)->pd.DataFrame:
    df =yf.download(tickers =ticker,period=period,interval=interval, auto_adjust =False)
    if df.empty:
        raise ValueError(f'no data returned for ticker{ticker},period{period},interval{interval}')
    df =df.reset_index()

    return df


    