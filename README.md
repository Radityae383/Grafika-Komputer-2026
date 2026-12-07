# Aplikasi Animasi 2D Kereta Pegunungan (Grafika Komputer)

## Deskripsi dan Tujuan Animasi
Aplikasi ini merupakan proyek animasi 2D berbasis Python yang menampilkan kereta uap melintas di jalur pegunungan pada suasana senja/golden hour, lengkap dengan awan bergerak, matahari bersinar, kepulan asap cerobong, kincir angin di bukit, serta kontrol kecepatan animasi (FPS), jeda (*Pause*), dan *Reset*.

Tujuan animasi ini adalah menerapkan konsep dasar grafika komputer 2D dan algoritma penggambaran primitif secara visual dan interaktif menggunakan Python di Thonny.

## Konsep Grafika Komputer yang Digunakan
- **Sistem Koordinat & Representasi Objek 2D:** Penempatan titik, garis, persegi panjang, segitiga, lingkaran, dan lapisan latar pada bidang koordinat 2D (`tk.Canvas`).
- **Algoritma Gambar Garis (Bresenham):** Digunakan pada fungsi `gambar_garis_bresenham` untuk menghitung langkah koordinat piksel/titik secara integer (seperti pada sinar matahari, baling-baling kincir angin, dan detail penyambung/roda).
- **Algoritma Gambar Lingkaran (Midpoint Circle):** Digunakan pada fungsi `gambar_lingkaran_midpoint` dengan simetri 8 arah untuk membentuk lingkaran/kontur (seperti pada matahari, poros kincir angin, dan roda).
- **Layering, Scene Composition, dan Z-Order:** Objek digambar berurutan dari lapisan terdalam ke terdepan (langit -> matahari -> awan -> pegunungan & perbukitan -> kincir angin -> asap -> rel -> kereta -> HUD informasi).
- **Pemodelan Objek & Aset:** Menggabungkan bentuk geometris terkomposisi serta dukungan aset gambar eksternal (`kereta_aset.png`, dengan *fallback* otomatis ke objek geometris jika file aset belum tersedia).

## Transformasi dan Teknik Animasi yang Diterapkan
- **Translasi (Gerakan Utama):** Pergerakan utama kereta di sepanjang sumbu X (`self.kereta_x`), serta pergeseran awan (`awan["x"]`) dan bantalan rel.
- **Rotasi:** Perputaran sudut baling-baling kincir angin (`self.sudut_kincir`), perputaran sudut sinar matahari, dan rotasi jari-jari roda pada mode *fallback* (`rotasi_titik`).
- **Scaling:** Perubahan skala ukuran matahari yang berdenyut halus (`self.skala_matahari`) serta pembesaran radius kepulan asap (`a["r"]`) saat mengepul ke udara.
- **Frame, Interval, dan Loop Animasi:** Diatur melalui *loop* `self.root.after(interval_ms, self.loop)` berdasarkan nilai `FPS Target` yang dapat diubah secara *real-time* menggunakan *slider*, disertai perhitungan `FPS nyata` dan waktu simulasi `t`.

## Library yang Digunakan
- `tkinter` (bawaan standar Python untuk GUI dan `Canvas`)
- `math` (bawaan standar Python untuk trigonometri pada rotasi dan posisi sudut)
- `time` (bawaan standar Python untuk menghitung selisih waktu antar-frame `dt`, FPS nyata, dan waktu simulasi)
- `os` (bawaan standar Python untuk pengecekan path file aset)

*Tidak memerlukan instalasi library pihak ketiga tambahan.*

## Cara Menjalankan Program
1. Pastikan **Python** dan **Thonny** sudah terpasang di komputer.
2. Unduh atau *clone* repository ini ke satu folder lokal.
3. (Opsional) Letakkan file aset gambar `kereta_aset.png` di folder yang sama dengan `animasi_kereta_2d.py` jika ingin menggunakan aset gambar kereta.
4. Buka file `animasi_kereta_2d.py` di **Thonny**.
5. Tekan **F5** (atau klik tombol **Run**) untuk menjalankan aplikasi.
6. Gunakan *slider* **FPS Target** untuk mengatur kecepatan animasi, tombol **Pause/Play** untuk menjeda/melanjutkan, dan **Reset** untuk mengulang simulasi dari awal.
