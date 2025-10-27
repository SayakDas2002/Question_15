import pandas as pd
from sqlalchemy import create_engine, text
import configparser
import urllib

# Load config and return SQLAlchemy engine
from sqlalchemy.engine import URL

def connect_to_ssmss():
    config = configparser.ConfigParser()
    config.read(r'C:\Users\sayak\Downloads\TEST 2\TEST\config.config')
 
    DRIVER = config['ssms']['DRIVER']
    SERVER = config['ssms']['SERVER']
    DATABASE = config['ssms']['DATABASE']
    UID = config['ssms']['UID']
    PWD = config['ssms']['PWD']
 
    connect_str = (f'DRIVER={DRIVER};'
                   f'SERVER={SERVER};'
                   f'DATABASE={DATABASE};'
                   f'UID={UID};'
                   f'PWD={PWD};')
   
    params = urllib.parse.quote_plus(connect_str)
    engine = create_engine(f'mssql+pyodbc:///?odbc_connect={params}')
 
    return engine



def load_to_ssms(df, table_name="TransformedResume"):
    engine = connect_to_ssmss()
    df.to_sql(table_name, engine, if_exists = 'replace', index=False)
    print(f"✅ Data loaded successfully into {table_name}")

    