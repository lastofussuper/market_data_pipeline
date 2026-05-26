# Market Data Pipeline
A lightweigth end-to-end data engineering project that ingests, transform and stores financial market data using python and sql

## Overview
This project demonstrates a simplified production level ETL pipeline for market data:
- Extract historical price from yfinance
- Transform and enrich the dataset with analytics features
- Load the processed data into SQLite
- Include logging, configuration management.

## Tech stack
- Python
- pandas
- SQLite
- SQL
- yaml config

## Pipeline Architecture
1. ##Extract##
- pull btc-usd historical daily market data from yfinance
2. ##Transform##
- Standardize schema
- Add daily returns
- Add 50day moving average
3. ##Load##
- Create table schema
- Load processed data into Sqlite

4. ##Observe##
- Log execution steps and pipeline status
5. ##Tech Stack##
- BeautifulSoup
- JSON
