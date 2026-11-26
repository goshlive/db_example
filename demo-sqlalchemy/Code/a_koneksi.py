from sqlalchemy import text
from db import engine

with engine.connect() as koneksi:
    nama_database = koneksi.execute(text("SELECT DATABASE()")).scalar()
    print("Koneksi berhasil ke:", nama_database)
