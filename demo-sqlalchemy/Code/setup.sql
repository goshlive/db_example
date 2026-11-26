DROP DATABASE IF EXISTS demo_sqlalchemy;
CREATE DATABASE demo_sqlalchemy CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE demo_sqlalchemy;

-- Tabel utama
CREATE TABLE mahasiswa (
    id INT PRIMARY KEY,
    nama VARCHAR(50) NOT NULL
);

-- Relasi 1-1: satu mahasiswa maksimal memiliki satu profil.
CREATE TABLE profil (
    mahasiswa_id INT PRIMARY KEY,
    kota VARCHAR(50) NOT NULL,
    FOREIGN KEY (mahasiswa_id) REFERENCES mahasiswa(id)
);

-- Relasi 1-N: satu mahasiswa dapat memiliki banyak catatan.
CREATE TABLE catatan (
    id INT PRIMARY KEY,
    mahasiswa_id INT NOT NULL,
    isi VARCHAR(100) NOT NULL,
    FOREIGN KEY (mahasiswa_id) REFERENCES mahasiswa(id)
);

CREATE TABLE mata_kuliah (
    id INT PRIMARY KEY,
    nama VARCHAR(50) NOT NULL
);

-- Relasi M-N: mahasiswa dan mata_kuliah dihubungkan oleh tabel krs.
CREATE TABLE krs (
    mahasiswa_id INT NOT NULL,
    matakuliah_id INT NOT NULL,
    PRIMARY KEY (mahasiswa_id, matakuliah_id),
    FOREIGN KEY (mahasiswa_id) REFERENCES mahasiswa(id),
    FOREIGN KEY (matakuliah_id) REFERENCES mata_kuliah(id)
);

-- VIEW: jumlah catatan untuk setiap mahasiswa (termasuk yang nol).
CREATE VIEW v_jumlah_catatan AS
SELECT m.id, m.nama, COUNT(c.id) AS jumlah_catatan
FROM mahasiswa AS m
LEFT JOIN catatan AS c ON c.mahasiswa_id = m.id
GROUP BY m.id, m.nama;

-- STORED PROCEDURE: mencari mahasiswa berdasarkan ID.
CREATE PROCEDURE sp_cari_mahasiswa(IN p_id INT)
SELECT id, nama FROM mahasiswa WHERE id = p_id;

-- FUNCTION: menghitung catatan milik satu mahasiswa.
CREATE FUNCTION fn_jumlah_catatan(p_id INT)
RETURNS INT
READS SQL DATA
RETURN (SELECT COUNT(*) FROM catatan WHERE mahasiswa_id = p_id);

-- TRIGGER (satu contoh): nama otomatis huruf kapital saat INSERT.
CREATE TRIGGER trg_nama_kapital
BEFORE INSERT ON mahasiswa
FOR EACH ROW
SET NEW.nama = UPPER(NEW.nama);

-- Data awal agar skrip b-f bisa dijalankan secara terpisah.
INSERT INTO mahasiswa (id, nama) VALUES (1, 'Ayu'), (2, 'Budi');
INSERT INTO mata_kuliah (id, nama) VALUES (1, 'Python'), (2, 'SQL');
INSERT INTO catatan (id, mahasiswa_id, isi) VALUES (1, 1, 'Catatan awal');
