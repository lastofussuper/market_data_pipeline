import pandas as pd
from datetime import datetime

def transform_market_data(df: pd.DataFrame,ticker: str,batch_id:str, logger=None)->pd.DataFrame:
    df =df.copy()

    df.columns =[col[0] if isinstance(col,tuple) else col for col in df.columns]

    rename_map ={
        'Date':'date',
        'Open':'open',
        'High': 'high',
        'Low': 'low',
        'Close':'close',
        'Volume': 'volume'
    }

    df =df.rename(columns =rename_map)

    #dq checks
    
    #missing data check
    required_cols =['date','open','high','low','close','volume']
    missing =[col for col in required_cols if col not in df.columns]

    if missing:
        raise ValueError(f'missing required columns:{missing}')

    #data coherent check-date
    df['date']=pd.to_datetime(df['date'],format='%Y-%m-%d',errors ='coerce')
    if df['date'].isna().any():
        raise ValueError(f'found invalid date in dataset')
    df['date']=df['date'].dt.date
    
    #data coherent check-numeric
    numeric_cols =['open','high','low','close','volume']
    for col in numeric_cols:
        df[col] =pd.to_numeric(df[col],errors='coerce')
    if df[numeric_cols].isna().any().any():
        if logger:
            logger.warning('found NaN values in numeric columns')
        
        df =df.dropna(subset=numeric_cols)

    invalid_volume =df[df['volume']<0]
    if not invalid_volume.empty:
        if logger:
            logger.warning(f'found {len(invalid_volume)} rows with negative volume')

    df =df.assign(ticker =ticker, 
    daily_return =df['close'].pct_change(), 
    ma_5 =df['close'].rolling(5).mean(),
    batch_id =batch_id,
    ingestion_time =datetime.utcnow().strftime('%Y-%m-%d %H:%M:%S')
    )

    df =df.drop_duplicates(subset=['date','ticker'])

    df =df[['date','ticker','open','high','low','close',
    'volume','daily_return','ma_5','batch_id','ingestion_time']]

    return df

