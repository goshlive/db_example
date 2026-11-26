from sqlalchemy import create_engine

# Ubah root dan password sesuai akun MySQL lokal Anda.
engine = create_engine("mysql+pymysql://root:password@localhost:3306/demo_sqlalchemy")
