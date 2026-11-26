from sqlalchemy.orm import Session
from db import engine
from models import KRS

with Session(engine) as db:
    # CREATE: mahasiswa dengan ID=1 mengambil mata kuliah dengan ID=1 (Python)
    k = KRS(mahasiswa_id=1, matakuliah_id=1)
    db.add(k)
    db.commit()

    # READ: telusuri tabel penghubung ke mata_kuliah
    print("READ:", db.get(KRS, (1, 1)).mata_kuliah.nama)

    # UPDATE: ganti pilihan dari Python (1) ke SQL (2)
    k.matakuliah_id = 2
    db.commit()
    print("UPDATE:", db.get(KRS, (1, 2)).mata_kuliah.nama)

    # DELETE: hapus pilihan mata kuliah mahasiswa 1
    db.delete(k)
    db.commit()
    print("DELETE: KRS mahasiswa 1 dihapus")
