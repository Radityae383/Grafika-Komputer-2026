import matplotlib.pyplot as plt

# Titik-titik poligon: [(x, y), ...]
segitiga = [(1, 1), (4, 1), (2.5, 4)]
persegi = [(6, 1), (8, 1), (8, 3), (6, 3)]
segi_lima = [(1, 5), (2, 7), (4, 7), (5, 5), (3, 4)]

# Pengembangan: poligon tambahan (segi enam)
segi_enam = [(6.5, 5.5), (7.5, 6.2), (8.5, 5.5), (8.5, 4.3), (7.5, 3.6), (6.5, 4.3)]


def get_xy(titik):
    """Memisahkan daftar koordinat (x, y) menjadi list x dan list y."""
    x = [p[0] for p in titik]
    y = [p[1] for p in titik]
    return x, y


def gambar_poligon(
    titik,
    nama_label,
    posisi_teks,
    warna_garis="blue",
    warna_isian=None,
    alpha_isian=0.3,
    linewidth=2,
    linestyle="-",
    marker="o",
    tampilkan_label_titik=True,
):
    """Menggambar poligon tertutup dengan opsi garis, isian, marker, dan label titik."""
    x, y = get_xy(titik)
    x_tutup = x + [x[0]]
    y_tutup = y + [y[0]]

    # Gambar isian (jika warna_isian diisi)
    if warna_isian is not None:
        plt.fill(x_tutup, y_tutup, color=warna_isian, alpha=alpha_isian, zorder=1)

    # Gambar garis dan marker (jika warna_garis diisi)
    if warna_garis is not None:
        plt.plot(
            x_tutup,
            y_tutup,
            color=warna_garis,
            linewidth=linewidth,
            linestyle=linestyle,
            marker=marker,
            markersize=6,
            zorder=2,
        )

    # Label nama poligon di tengah/area bentuk
    plt.text(
        posisi_teks[0],
        posisi_teks[1],
        nama_label,
        ha="center",
        va="center",
        fontsize=10,
        fontweight="bold",
        color="#222222",
        zorder=3,
    )

    # Label koordinat pada setiap titik sudut (opsional)
    if tampilkan_label_titik:
        for xi, yi in titik:
            plt.annotate(
                f"({xi},{yi})",
                (xi, yi),
                textcoords="offset points",
                xytext=(4, 4),
                fontsize=8,
                color="#333333",
                zorder=4,
            )


def main():
    plt.figure(figsize=(8, 6))

    # 1. Segitiga (garis + isian merah)
    gambar_poligon(
        segitiga,
        nama_label="Segitiga",
        posisi_teks=(2.5, 4.3),
        warna_garis="red",
        warna_isian="red",
        alpha_isian=0.3,
        linewidth=2,
        marker="o",
        tampilkan_label_titik=True,
    )

    # 2. Persegi (garis + isian biru)
    gambar_poligon(
        persegi,
        nama_label="Persegi",
        posisi_teks=(7.0, 3.3),
        warna_garis="blue",
        warna_isian="blue",
        alpha_isian=0.3,
        linewidth=2,
        marker="s",
        tampilkan_label_titik=True,
    )

    # 3. Segi Lima (garis + isian hijau)
    gambar_poligon(
        segi_lima,
        nama_label="Segi Lima",
        posisi_teks=(3.0, 7.3),
        warna_garis="green",
        warna_isian="green",
        alpha_isian=0.3,
        linewidth=2,
        marker="^",
        tampilkan_label_titik=True,
    )

    # 4. Pengembangan: Segi Enam (contoh hanya garis tanpa isian dengan garis putus-putus)
    gambar_poligon(
        segi_enam,
        nama_label="Segi Enam",
        posisi_teks=(7.5, 6.55),
        warna_garis="purple",
        warna_isian=None,
        linewidth=2.5,
        linestyle="--",
        marker="D",
        tampilkan_label_titik=True,
    )

    # Atur tampilan grafik
    plt.xlim(0, 9.5)
    plt.ylim(0, 8)
    plt.xticks(range(0, 10, 1))
    plt.yticks(range(0, 9, 1))
    plt.xlabel("X", fontsize=11)
    plt.ylabel("Y", fontsize=11)
    plt.title("Visualisasi Poligon dengan Python", fontsize=12, fontweight="bold")
    plt.grid(True, linestyle="--", alpha=0.7, zorder=0)

    plt.tight_layout()
    plt.savefig("hasil_poligon.png", dpi=300)
    plt.show()


if __name__ == "__main__":
    main()