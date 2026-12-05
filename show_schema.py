from sqlalchemy import text

from app.db import engine

with engine.connect() as conn:
    sql = conn.execute(
        text("SELECT sql FROM sqlite_master WHERE name = 'products'")
    ).scalar()
    print(sql)