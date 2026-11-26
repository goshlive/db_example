from sqlalchemy import text
from db import engine

with engine.begin() as db:
    # VIEW
    print("VIEW:", db.execute(text("SELECT * FROM v_jumlah_catatan")).all())

    # FUNCTION
    print("FUNCTION:", db.execute(
        text("SELECT fn_jumlah_catatan(:id)"), {"id": 1}
    ).scalar())

    # TRIGGER: INSERT otomatis mengubah 'sari' menjadi 'SARI'
    db.execute(text("INSERT INTO mahasiswa (id, nama) VALUES (99, 'sari')"))
    print("TRIGGER:", db.execute(
        text("SELECT nama FROM mahasiswa WHERE id = 99")
    ).scalar())
    db.execute(text("DELETE FROM mahasiswa WHERE id = 99"))

# STORED PROCEDURE: letakkan terakhir agar hasil CALL selesai dibaca.
with engine.connect() as db:
    print("PROCEDURE:", db.execute(
        text("CALL sp_cari_mahasiswa(:id)"), {"id": 1}
    ).all())
