import matplotlib.pyplot as plt

# Daftar titik (vertex) untuk minimal 3 jenis poligon berbeda sesuai modul
poligon_data = [
    {
        "nama": "Segitiga",
        "vertex": [(1, 1), (5, 1), (3, 4)],
        "warna_garis": "blue",
        "warna_isi": "lightblue",
        "marker": "o",
        "file_png": "poligon_segitiga.png",
    },
    {
        "nama": "Persegi",
        "vertex": [(1, 1), (5, 1), (5, 5), (1, 5)],
        "warna_garis": "navy",
        "warna_isi": "skyblue",
        "marker": "s",
        "file_png": "poligon_persegi.png",
    },
    {
        "nama": "Segi-Lima",
        "vertex": [(1, 1), (4, 1), (5, 3), (3, 5), (1, 3)],
        "warna_garis": "blue",
        "warna_isi": "lightskyblue",
        "marker": "o",
        "file_png": "poligon_segilima.png",
    },
    {
        "nama": "Segi-Enam",
        "vertex": [(2, 1), (4, 1), (5, 3), (4, 5), (2, 5), (1, 3)],
        "warna_garis": "royalblue",
        "warna_isi": "paleturbo",
        "marker": "D",
        "file_png": "poligon_segienam.png",
    },
]


def gambar_poligon_tunggal(item):
    """Menggambar satu poligon tertutup dengan isian warna dan menyimpannya ke PNG."""
    vertex = item["vertex"]
    tertutup = vertex + [vertex[0]]
    x = [p[0] for p in tertutup]
    y = [p[1] for p in tertutup]

    plt.figure(figsize=(6, 5))
    plt.plot(x, y, color=item["warna_garis"], marker=item["marker"], linewidth=2, zorder=2)
    plt.fill(x, y, color=item["warna_isi"], alpha=0.45, zorder=1)

    # Beri label koordinat pada tiap vertex
    for vx, vy in vertex:
        plt.annotate(
            f"({vx},{vy})",
            (vx, vy),
            textcoords="offset points",
            xytext=(5, 5),
            fontsize=8.5,
            color="#222222",
        )

    plt.xlim(0, 6)
    plt.ylim(0, 6)
    plt.xticks(range(0, 7))
    plt.yticks(range(0, 7))
    plt.grid(True, linestyle="--", alpha=0.6, zorder=0)
    plt.gca().set_aspect("equal")
    plt.title(f"Poligon ({item['nama']})", fontsize=12, fontweight="bold")
    plt.xlabel("X")
    plt.ylabel("Y")
    plt.tight_layout()

    plt.savefig(item["file_png"], dpi=300)
    print(f"Tersimpan: {item['file_png']}")
    plt.show()


def gambar_gabungan_semua():
    """Menampilkan ringkasan 4 poligon dalam satu figure dan menyimpannya ke PNG."""
    fig, axes = plt.subplots(2, 2, figsize=(10, 9))

    for ax, item in zip(axes.flat, poligon_data):
        vertex = item["vertex"]
        tertutup = vertex + [vertex[0]]
        x = [p[0] for p in tertutup]
        y = [p[1] for p in tertutup]

        ax.plot(x, y, color=item["warna_garis"], marker=item["marker"], linewidth=2, zorder=2)
        ax.fill(x, y, color=item["warna_isi"], alpha=0.45, zorder=1)

        ax.set_xlim(0, 6)
        ax.set_ylim(0, 6)
        ax.set_xticks(range(0, 7))
        ax.set_yticks(range(0, 7))
        ax.grid(True, linestyle="--", alpha=0.6, zorder=0)
        ax.set_aspect("equal")
        ax.set_title(f"Poligon ({item['nama']})", fontsize=11, fontweight="bold")
        ax.set_xlabel("X")
        ax.set_ylabel("Y")

    plt.suptitle("Variasi Poligon - Praktikum Grafika Komputer", fontsize=13, fontweight="bold")
    plt.tight_layout()
    plt.savefig("semua_poligon.png", dpi=300)
    print("Tersimpan: semua_poligon.png")
    plt.show()


if __name__ == "__main__":
    # Menggambar masing-masing poligon (Segitiga, Persegi, Segi-Lima, Segi-Enam) & simpan PNG
    for data in poligon_data:
        gambar_poligon_tunggal(data)

    # Menampilkan & menyimpan ringkasan semua poligon sekaligus
    gambar_gabungan_semua()