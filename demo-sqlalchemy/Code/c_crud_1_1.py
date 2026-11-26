from sqlalchemy.orm import Session
from db import engine
from models import Mahasiswa, Profil

with Session(engine) as db:
    # CREATE: prodil mahasiswa dengan ID=1
    p = Profil(mahasiswa_id=1, kota="Denpasar")
    db.add(p)
    db.commit()

    # READ: akses profil dari objek mahasiswa
    print("READ:", db.get(Mahasiswa, 1).profil.kota)

    # UPDATE
    p.kota = "Ubud"
    db.commit()
    print("UPDATE:", db.get(Profil, 1).kota)

    # DELETE
    db.delete(p)
    db.commit()
    print("DELETE: profil mahasiswa 1 dihapus")
