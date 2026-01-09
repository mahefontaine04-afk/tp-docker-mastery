import time
import os
import psycopg2
from flask import Flask

app = Flask(__name__)

def get_db_connection():
    # On attend un peu que la DB soit prête (sécurité supplémentaire)
    time.sleep(2)
    return psycopg2.connect(
        host="db",
        database=os.environ=POSTGRES_D,
        user=os.environ=POSTGRES_USER,
        password=os.environ=Tssr.info@2023
    )

@app.route('/')
def hello():
    try:
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute('SELECT version();')
        db_version = cur.fetchone()
        cur.close()
        conn.close()
        return f"<h1>Succès !</h1><p>App connectée à : {db_version}</p>"
    except Exception as e:
        return f"<h1>Erreur</h1><p>{str(e)}</p>"

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000)
