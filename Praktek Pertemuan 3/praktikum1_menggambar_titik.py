import matplotlib.pyplot as plt

# Daftar titik: (x, y, label, warna_rgb_atau_nama, ukuran_marker, bentuk_marker)
# Format RGB di matplotlib menggunakan tuple (R, G, B) dengan rentang nilai 0.0 - 1.0
titik = [
    (1, 2, "A", (0.85, 0.15, 0.15), 110, "o"),   # Merah (RGB) - lingkaran
    (3, 4, "B", (0.10, 0.35, 0.85), 140, "s"),   # Biru (RGB) - kotak
    (5, 1, "C", (0.10, 0.65, 0.25), 120, "^"),   # Hijau (RGB) - segitiga atas
    (4, 3, "D", (0.95, 0.55, 0.05), 150, "D"),   # Oranye (RGB) - diamond
    (2, 5, "E", (0.55, 0.15, 0.75), 130, "P"),   # Ungu (RGB) - plus tebal
]

# Pisahkan koordinat dan atribut lainnya
x = [t[0] for t in titik]
y = [t[1] for t in titik]
label = [t[2] for t in titik]
warna = [t[3] for t in titik]
ukuran = [t[4] for t in titik]

# Buat figure dan axis
fig, ax = plt.subplots(figsize=(6, 5))

# 1. Tambahkan garis penghubung antar titik (opsional / pengembangan)
ax.plot(x, y, linestyle="--", linewidth=1.2, color="#888888", alpha=0.7, zorder=1, label="Jalur Titik")

# 2. Plot setiap titik dengan ukuran dan bentuk marker berbeda
for xi, yi, lab, col, sz, mk in titik:
    ax.scatter(
        xi,
        yi,
        c=[col],
        s=sz,
        marker=mk,
        edgecolors="#222222",
        linewidths=0.8,
        zorder=2,
    )
    # Tambahkan label nama titik dan koordinat (x, y)
    ax.annotate(
        f"{lab}({xi}, {yi})",
        (xi, yi),
        textcoords="offset points",
        xytext=(6, 6),
        fontsize=10,
        fontweight="bold",
        color="#222222",
    )

# Atur batas sumbu, ticks, grid, dan judul grafik
ax.set_xlim(0, 6)
ax.set_ylim(0, 6)
ax.set_xticks(range(0, 7, 1))
ax.set_yticks(range(0, 7, 1))
ax.set_xlabel("X", fontsize=11)
ax.set_ylabel("Y", fontsize=11)
ax.set_title("Visualisasi Beberapa Titik pada Bidang Koordinat", fontsize=12, fontweight="bold")
ax.grid(True, linestyle="--", alpha=0.7, zorder=0)

plt.tight_layout()

# 3. Simpan hasil gambar ke file PNG
plt.savefig("hasil_titik_koordinat.png", dpi=300)
plt.show()