###Etapa 3: Cambios en docker-compose para persistencia de datos y healthchecks
La estructura permanece prácticamente igual:

  IA-Data-Automation-Pipeline/
  ├── docker-compose.yaml
  ├── dockerfile
  ├── .env
  ├── data/processed/{rawdata.csv, cleaned_data.csv}
  ├── sql/{init-db.sql, 01_raw.sql, 02_clean.sql}
  └── src/load_raw.py

