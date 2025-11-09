# test_connection.py
from database import SessionLocal

try:
    db = SessionLocal()
    result = db.execute("SELECT version();")
    print("Conectado ao banco com sucesso!")
    print("Versão do PostgreSQL:", result.fetchone())
finally:
    db.close()
