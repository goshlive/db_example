from sqlalchemy.orm import Session
from db import engine
from models import Mahasiswa, Catatan

with Session(engine) as db:
    # CREATE: membuat catatan baru dengan ID=2 untuk profil mahasiswa dengan ID=1
    c = Catatan(id=2, mahasiswa_id=1, isi="Belajar Python")
    db.add(c)
    db.commit()

    # READ: mahasiswa dapat memiliki banyak catatan
    print("READ:", [x.isi for x in db.get(Mahasiswa, 1).catatan])

    # UPDATE catatan mahasiswa dengan Catatan ID=2
    c.isi = "Belajar SQLAlchemy"
    db.commit()
    print("UPDATE:", db.get(Catatan, 2).isi)

    # DELETE catatan dengan ID=2
    db.delete(c)
    db.commit()
    print("DELETE: catatan 2 dihapus")
