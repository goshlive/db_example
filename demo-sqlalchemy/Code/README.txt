PRAKTIKUM SQLALCHEMY + MYSQL
============================
Syarat: Python 3.10+ dan MySQL 8.x (server MySQL harus menyala).

1) Jalankan SETUP database dari terminal (MySQL client):
   mysql -u root -p < setup.sql
   NOTE: setup.sql MENGHAPUS dan membuat ulang database kelas_sqlalchemy.
   Jalankan dari direktori tempat file-file ini berada.

2) Buat Python Environment baru, jika belum ada. Contoh berikut membuat environment 'python_pro':
   python -m venv .python_pro

3) Gunakan Python Environment dan install library Python yang dibutuhkan:
   (python_pro) D:\>python -m pip install -r requirements.txt

4) Buka db.py; ganti root/password sesuai akun MySQL lokal.
   Bila password berisi karakter khusus (@, :, /, #), buat password latihan
   sederhana atau encode karakter khusus dalam URL koneksi.

5) Jalankan satu per satu:
   (python_pro) D:\>python a_koneksi.py
   (python_pro) D:\>python b_crud_mahasiswa.py
   (python_pro) D:\>python c_crud_1_1.py
   (python_pro) D:\>python d_crud_1_n.py
   (python_pro) D:\>python e_crud_m_n.py
   (python_pro) D:\>python f_view_procedure_function_trigger.py