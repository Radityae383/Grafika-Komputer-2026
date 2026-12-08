import matplotlib.pyplot as plt


def midpoint_circle(xc, yc, r):
    """Menghitung titik-titik keliling lingkaran menggunakan Midpoint Circle Algorithm."""
    x, y = 0, r
    d = 1 - r
    points = []

    while x <= y:
        # Mencerminkan titik ke 8 oktan lingkaran
        for px, py in [
            (x, y),
            (y, x),
            (-x, y),
            (-y, x),
            (x, -y),
            (y, -x),
            (-x, -y),
            (-y, -x),
        ]:
            if (xc + px, yc + py) not in points:
                points.append((xc + px, yc + py))

        if d < 0:
            d = d + 2 * x + 3
        else:
            d = d + 2 * (x - y) + 5
            y -= 1
        x += 1

    return points


def gambar_dan_simpan_lingkaran(xc, yc, r, warna="red", nama_file=None):
    """Memvisualisasikan hasil perhitungan koordinat lingkaran dan menyimpannya ke PNG."""
    pts = midpoint_circle(xc, yc, r)
    print(f"Total titik unik lingkaran (r = {r}): {len(pts)} titik")
    print(f"Daftar koordinat (r = {r}): {pts}\n")

    x, y = zip(*pts)

    plt.figure(figsize=(5.5, 5.5))
    plt.scatter(x, y, s=60, c=warna, label=f"Piksel Lingkaran (r={r})", zorder=3)

    # Tandai titik pusat lingkaran
    plt.scatter([xc], [yc], s=50, c="blue", marker="x", label=f"Pusat ({xc}, {yc})", zorder=4)

    batas = r + 2
    plt.xlim(xc - batas, xc + batas)
    plt.ylim(yc - batas, yc + batas)
    plt.xticks(range(xc - batas, xc + batas + 1, 2))
    plt.yticks(range(yc - batas, yc + batas + 1, 2))

    plt.axis("equal")
    plt.grid(True, linestyle="--", alpha=0.6, zorder=0)
    plt.title(f"Lingkaran (r = {r}) - Midpoint Algorithm", fontsize=11, fontweight="bold")
    plt.xlabel("X")
    plt.ylabel("Y")
    plt.legend(loc="upper right")
    plt.tight_layout()

    # Tugas 3: Simpan hasil gambar (.png) pada folder praktikum
    if nama_file:
        plt.savefig(nama_file, dpi=300)
        print(f"Gambar berhasil disimpan sebagai: {nama_file}")

    plt.show()


if __name__ == "__main__":
    # Tugas 1: Jalankan contoh lingkaran dengan r = 5
    gambar_dan_simpan_lingkaran(
        xc=0,
        yc=0,
        r=5,
        warna="red",
        nama_file="lingkaran_r5.png",
    )

    # Tugas 2 & 3: Ubah jari-jari lingkaran menjadi r = 8 dan simpan sebagai PNG
    gambar_dan_simpan_lingkaran(
        xc=0,
        yc=0,
        r=8,
        warna="darkgreen",
        nama_file="lingkaran_r8.png",
    )