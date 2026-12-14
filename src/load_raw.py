import os
from pathlib import Path

import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.engine import URL

ROOT = Path(__file__).resolve().parent.parent
load_dotenv(ROOT / ".env")

CSV_PATH = ROOT / "data" / "processed" / "rawdata.csv"
SQL_DIR = ROOT / "sql"

RAW_COLUMNS = [
    "trade_date", "stock_index", "open_price", "close_price", "daily_high",
    "daily_low", "trading_volume", "gdp_growth_pct", "inflation_rate_pct",
    "unemployment_rate_pct", "interest_rate_pct", "consumer_confidence_index",
    "government_debt_billion_usd", "corporate_profits_billion_usd",
    "forex_usd_eur", "forex_usd_jpy", "crude_oil_price_usd_per_barrel",
    "gold_price_usd_per_ounce", "real_estate_index", "retail_sales_billion_usd",
    "bankruptcy_rate_pct", "mergers_acquisitions_deals",
    "venture_capital_funding_billion_usd", "consumer_spending_billion_usd",
]


def get_engine():
    url = URL.create(
        "postgresql+psycopg2",
        username=os.environ["POSTGRES_USER"],
        password=os.environ["POSTGRES_PASSWORD"],
        host=os.getenv("POSTGRES_HOST", "localhost"),   # dentro de Docker sería "postgres"
        port=int(os.getenv("POSTGRES_PORT", "5432")),
        database=os.environ["POSTGRES_DB"],
    )
    return create_engine(url)


def run_sql_file(engine, filename):
    sql = (SQL_DIR / filename).read_text(encoding="utf-8")
    with engine.begin() as conn:
        conn.exec_driver_sql(sql)


def load_raw(engine):
    df = pd.read_csv(CSV_PATH, dtype=str)      
    assert len(df.columns) == len(RAW_COLUMNS), "El CSV no tiene las 24 columnas esperadas"
    df.columns = RAW_COLUMNS
    with engine.begin() as conn:
        conn.exec_driver_sql("TRUNCATE raw.finance_economics")   # idempotente
        df.to_sql("finance_economics", conn, schema="raw",
                  if_exists="append", index=False, method="multi", chunksize=500)
    return len(df)



def main():
    engine = get_engine()
    run_sql_file(engine, "01_raw.sql")
    n = load_raw(engine)
    print(f"raw.finance_economics: {n} filas cargadas")
    run_sql_file(engine, "02_clean.sql")
    print("clean.finance_economics: vista creada")


    n_raw = pd.read_sql("SELECT COUNT(*) AS n FROM raw.finance_economics", engine)["n"][0]
    n_clean = pd.read_sql("SELECT COUNT(*) AS n FROM clean.finance_economics", engine)["n"][0]
    print(f"raw={n_raw}, clean={n_clean}, iguales={n_raw == n_clean}")

if __name__ == "__main__":
    main()
