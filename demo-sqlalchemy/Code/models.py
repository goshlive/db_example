from sqlalchemy import Column, ForeignKey, Integer, String
from sqlalchemy.orm import declarative_base, relationship

Base = declarative_base()


class Mahasiswa(Base):
    __tablename__ = "mahasiswa"
    id = Column(Integer, primary_key=True)
    nama = Column(String(50), nullable=False)
    # Relasi 1:0..1 ke Profil
    profil = relationship("Profil", back_populates="mahasiswa", uselist=False)
    # Relasi 1:0..* ke Catatan
    catatan = relationship("Catatan", back_populates="mahasiswa")
    # Relasi 1:0..* ke KRS
    krs = relationship("KRS", back_populates="mahasiswa")


class Profil(Base):
    __tablename__ = "profil"
    mahasiswa_id = Column(Integer, ForeignKey("mahasiswa.id"), primary_key=True)
    kota = Column(String(50), nullable=False)
    # Relasi 0..1:1 ke Mahasiswa
    mahasiswa = relationship("Mahasiswa", back_populates="profil")


class Catatan(Base):
    __tablename__ = "catatan"
    id = Column(Integer, primary_key=True)
    mahasiswa_id = Column(Integer, ForeignKey("mahasiswa.id"), nullable=False)
    isi = Column(String(100), nullable=False)
    # Relasi 0..1:1 ke Mahasiswa
    mahasiswa = relationship("Mahasiswa", back_populates="catatan")


class MataKuliah(Base):
    __tablename__ = "mata_kuliah"
    id = Column(Integer, primary_key=True)
    nama = Column(String(50), nullable=False)
    # Relasi 1:0..* ke KRS
    krs = relationship("KRS", back_populates="mata_kuliah")


class KRS(Base):
    __tablename__ = "krs"
    mahasiswa_id = Column(Integer, ForeignKey("mahasiswa.id"), primary_key=True)
    matakuliah_id = Column(Integer, ForeignKey("mata_kuliah.id"), primary_key=True)
    # Relasi 0..*:1 ke Mahasiswa
    mahasiswa = relationship("Mahasiswa", back_populates="krs")
    # Relasi 0..*:1 ke MataKuliah
    mata_kuliah = relationship("MataKuliah", back_populates="krs")
