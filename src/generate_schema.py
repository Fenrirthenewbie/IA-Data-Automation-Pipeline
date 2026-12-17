import os
import re
from pathlib import Path

import pandas as pd
from dotenv import load_dotenv
from ollama import Client

ROOT = Path(__file__).resolve().parent.parent
load_dotenv(ROOT / ".env")

CSV_PATH = ROOT / "data" / "processed" / "rawdata.csv"
OUT_PATH = ROOT / "sql" / "generated" / "01_raw_ollama.sql"

OLLAMA_HOST = os.getenv("OLLAMA_HOST", "host.docker.internal")
OLLAMA_PORT = os.getenv("OLLAMA_PORT", "11434")
MODEL = os.getenv("OLLAMA_MODEL_NAME", "qwen3.5:4b")


def extract_sql(text: str) -> str:
    """Si el modelo envolvió el SQL en ```sql ... ```, devuelve solo el contenido."""
    m = re.search(r"```(?:sql)?\s*(.*?)```", text, re.DOTALL | re.IGNORECASE)
    return (m.group(1) if m else text).strip()


def main():
    host = OLLAMA_HOST if OLLAMA_HOST.startswith("http") else f"http://{OLLAMA_HOST}"
    client = Client(host=f"{host}:{OLLAMA_PORT}", timeout=300)


    sample = pd.read_csv(CSV_PATH, dtype=str).head(10).to_csv(index=False)
    prompt = f"""You are a PostgreSQL data engineer.
                Generate ONLY a valid PostgreSQL CREATE TABLE IF NOT EXISTS statement for table raw.finance_economics.
                Use snake_case column names, in the same order as the CSV, and TEXT for every column.
                Output ONLY raw SQL, no markdown, no explanations.

                CSV sample:
                {sample}
                """

    chunks = []
    for part in client.generate(
        model=MODEL,
        prompt=prompt,
        options={"temperature": 0},
        think=False,        # solo lo aceptan los modelos con modo "thinking"
        stream=True,
    ):
        piece = part["response"]
        print(piece, end="", flush=True)
        chunks.append(piece)
    print()

    sql = extract_sql("".join(chunks))


    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(f"CREATE SCHEMA IF NOT EXISTS raw;\n{sql}\n", encoding="utf-8")
    print(f"Propuesta guardada en {OUT_PATH}")
    print("Compará con:  diff sql/01_raw.sql sql/generated/01_raw_ollama.sql")


if __name__ == "__main__":
    main()