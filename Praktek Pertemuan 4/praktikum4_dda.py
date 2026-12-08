import matplotlib.pyplot as plt
import numpy as np


def dda_line(x1, y1, x2, y2):
    """Menghitung daftar koordinat piksel garis menggunakan algoritma DDA."""
    dx = x2 - x1
    dy = y2 - y1
    steps = int(max(abs(dx), abs(dy)))

    if steps == 0:
        return [(round(x1), round(y1))]

    x_inc = dx / steps
    y_inc = dy / steps

    x, y = float(x1), float(y1)
    pixels = []

    for _ in range(steps + 1):
        pixels.append((round(x), round(y)))
        x += x_inc
        y += y_inc

    return pixels


def visualisasikan_dda(x1, y1, x2, y2, warna_piksel="red", judul_tambahan=""):
    """Memvisualisasikan garis ideal, piksel hasil DDA, serta label koordinat tiap titik."""
    pixels = dda_line(x1, y1, x2, y2)
    print(f"Koordinat piksel ({x1}, {y1}) -> ({x2}, {y2}): {pixels}")

    x_vals, y_vals = zip(*pixels)

    plt.figure(figsize=(6, 5))
    plt.plot([x1, x2], [y1, y2], "b--", linewidth=1.2, label="Garis ideal")
    plt.scatter(
        x_vals,
        y_vals,
        c=warna_piksel,
        s=100,
        marker="s",
        label="Piksel hasil DDA",
        zorder=3,
    )

    # Tugas 3: Menampilkan koordinat piksel pada setiap titik
    for px, py in pixels:
        plt.annotate(
            f"({px}, {py})",
            (px, py),
            textcoords="offset points",
            xytext=(5, 5),
            fontsize=9,
            fontweight="bold",
            color="#222222",
        )

    max_x = max(x1, x2, max(x_vals))
    max_y = max(y1, y2, max(y_vals))
    plt.xticks(range(0, max_x + 3))
    plt.yticks(range(0, max_y + 3))
    plt.xlim(-0.5, max_x + 2)
    plt.ylim(-0.5, max_y + 2)
    plt.grid(True, linestyle="--", alpha=0.5)
    plt.xlabel("X")
    plt.ylabel("Y")
    plt.legend()

    judul = f"Implementasi DDA: Garis ({x1},{y1}) ke ({x2},{y2})"
    if judul_tambahan:
        judul += f" [{judul_tambahan}]"
    plt.title(judul, fontsize=11, fontweight="bold")
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    # Tugas 1: Kasus uji utama (2, 2) -> (8, 5)
    visualisasikan_dda(2, 2, 8, 5, warna_piksel="red", judul_tambahan="Kasus Utama")

    # Tugas 2: Uji dengan koordinat lain (1, 1) -> (7, 6)
    visualisasikan_dda(1, 1, 7, 6, warna_piksel="green", judul_tambahan="Uji Koordinat")

    # Tugas 4: Garis dengan kemiringan negatif (8, 5) -> (2, 2)
    visualisasikan_dda(8, 5, 2, 2, warna_piksel="purple", judul_tambahan="Kemiringan Negatif")