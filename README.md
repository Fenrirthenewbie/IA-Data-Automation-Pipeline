### Etapa 4: Integracio de Ollama al proyecto para armar esquema d base de datos.

#### Esquema actualizado
```
IA-Data-Automation-Pipeline/
├── docker-compose.yaml
├── dockerfile
├── .env
├── data/processed/{rawdata.csv, cleaned_data.csv}
├── sql/{init-db.sql, 01_raw.sql, 02_clean.sql}
├── src/generate_schema.py
└── src/load_raw.py
```

________________________________________________________________________

Es necesario una conexión con tu Ollama local desde el contenedor docker
Si tenés suerte con un simple __ollama serve__ desde tu terminal basta.

Para verificar que el servidor de ollama va a escuchar a tu app desde el contenedor ejecutá estos comandos en terminal:
```
	cd ~/path-to-the-root-folder-of-your-project
	docker compose run --rm --no-deps --entrypoint sh app -c 'getent hosts host.docker.internal'
	docker compose run --rm --no-deps app python -c "from ollama import Client; print(Client(host='http://host.docker.internal:11434').list())"
```

Para correr el programa usa los comandos:

```
docker compose up

```
y para solo generar el schema y comparar corre:

```
docker compose run --rm app python src/generate_schema.py
docker compose run --rm --no-deps app python src/generate_schema.py
diff sql/01_raw.sql sql/generated/01_raw_ollama.sql
```
