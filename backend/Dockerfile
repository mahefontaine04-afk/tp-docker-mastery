FROM python:3.9-slim
WORKDIR /app
# Installation des dépendances système pour psycopg2
RUN apt-get update && apt-get install -y libpq-dev gcc
# Installation des librairies Python
RUN pip install flask psycopg2
# Copie du code
COPY . .
CMD ["python", "app.py"]
