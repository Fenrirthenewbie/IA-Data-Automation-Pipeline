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


def get_engine():
    url = URL.create(
        "postgresql+psycopg2",
        username=os.environ["POSTGRES_USER"],
        password=os.environ["POSTGRES_PASSWORD"],
        host=os.getenv("POSTGRES_HOST", "localhost"),  # dentro de Docker: "postgres"
        port=int(os.getenv("POSTGRES_PORT", "5432")),
        database=os.environ["POSTGRES_DB"],
    )
    return create_engine(url)


def run_sql_file(engine, filename):
    sql = (SQL_DIR / filename).read_text(encoding="utf-8")
    with engine.begin() as conn:
        conn.exec_driver_sql(sql)


def load_raw(engine):
    """COPY mapea las columnas del CSV a las de la tabla por posición."""
    raw = engine.raw_connection()
    try:
        with raw.cursor() as cur, open(CSV_PATH, encoding="utf-8") as f:
            cur.execute("TRUNCATE raw.finance_economics")  # idempotente
            cur.copy_expert(
                "COPY raw.finance_economics FROM STDIN WITH (FORMAT csv, HEADER true)", f
            )
            n = cur.rowcount
        raw.commit()
    except Exception:
        raw.rollback()
        raise
    finally:
        raw.close()
    return n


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