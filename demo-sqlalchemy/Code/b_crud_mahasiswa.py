from sqlalchemy.orm import Session
from db import engine
from models import Mahasiswa

with Session(engine) as db:
    # Membuat mahasiswa dengan nama Cici dan ID=10
    m = Mahasiswa(id=10, nama="Cici")
    db.add(m)
    db.commit()

    # Membaca data mahasiswa
    m = db.get(Mahasiswa, 10)
    print("READ:", m.id, m.nama)

    # Mengubah nama dari Cici menjadi Citra untuk data dengan ID=10
    m.nama = "Citra"
    db.commit()
    print("UPDATE:", db.get(Mahasiswa, 10).nama)

    # Hapus data dengan ID=10
    db.delete(m)
    db.commit()
    print("DELETE: mahasiswa 10 dihapus")
