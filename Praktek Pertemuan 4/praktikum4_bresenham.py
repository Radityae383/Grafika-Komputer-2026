import matplotlib.pyplot as plt
import numpy as np


def bresenham_line(x1, y1, x2, y2, tampilkan_p=True):
    """
    Menghitung daftar koordinat piksel garis menggunakan algoritma Bresenham.
    Mendukung berbagai kemiringan (termasuk kemiringan negatif dan |dy| > |dx|).
    """
    pixels = []
    dx = abs(x2 - x1)
    dy = abs(y2 - y1)

    sx = 1 if x1 < x2 else -1
    sy = 1 if y1 < y2 else -1

    x, y = x1, y1

    if tampilkan_p:
        print(f"\n=== Tabel Parameter p: ({x1}, {y1}) -> ({x2}, {y2}) ===")
        print(f"{'k':<3} | {'p_awal':<8} | {'Aksi':<18} | {'(x_k, y_k)':<12} | {'p_baru':<8}")
        print("-" * 60)

    # Kasus 1: |dx| >= |dy| (langkah utama pada sumbu X)
    if dx >= dy:
        p = 2 * dy - dx
        for k in range(dx + 1):
            p_awal = p
            if k == 0:
                aksi = "Titik awal"
                p_baru = p
            else:
                if p < 0:
                    x += sx
                    p = p + 2 * dy
                    aksi = f"p < 0 (x {sx:+d}, y tetap)"
                else:
                    x += sx
                    y += sy
                    p = p + 2 * dy - 2 * dx
                    aksi = f"p >= 0 (x {sx:+d}, y {sy:+d})"
                p_baru = p

            pixels.append((x, y))
            if tampilkan_p:
                print(f"{k:<3} | {p_awal:<8} | {aksi:<18} | ({x:>2}, {y:>2}){'':<5} | {p_baru:<8}")

    # Kasus 2: |dy| > |dx| (langkah utama pada sumbu Y)
    else:
        p = 2 * dx - dy
        for k in range(dy + 1):
            p_awal = p
            if k == 0:
                aksi = "Titik awal"
                p_baru = p
            else:
                if p < 0:
                    y += sy
                    p = p + 2 * dx
                    aksi = f"p < 0 (x tetap, y {sy:+d})"
                else:
                    x += sx
                    y += sy
                    p = p + 2 * dx - 2 * dy
                    aksi = f"p >= 0 (x {sx:+d}, y {sy:+d})"
                p_baru = p

            pixels.append((x, y))
            if tampilkan_p:
                print(f"{k:<3} | {p_awal:<8} | {aksi:<18} | ({x:>2}, {y:>2}){'':<5} | {p_baru:<8}")

    return pixels


def visualisasikan_bresenham(x1, y1, x2, y2, warna_piksel="red", judul_tambahan=""):
    """Memvisualisasikan garis ideal, piksel hasil Bresenham, serta koordinat tiap piksel."""
    pixels = bresenham_line(x1, y1, x2, y2, tampilkan_p=True)
    print(f"Koordinat piksel ({x1}, {y1}) -> ({x2}, {y2}): {pixels}")

    x_vals, y_vals = zip(*pixels)

    plt.figure(figsize=(6.5, 5.2))
    plt.plot([x1, x2], [y1, y2], "b--", linewidth=1.2, label="Garis ideal")
    plt.scatter(
        x_vals,
        y_vals,
        c=warna_piksel,
        s=100,
        marker="s",
        label="Piksel hasil Bresenham",
        zorder=3,
    )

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

    judul = f"Implementasi Bresenham: Garis ({x1},{y1}) ke ({x2},{y2})"
    if judul_tambahan:
        judul += f" [{judul_tambahan}]"
    plt.title(judul, fontsize=11, fontweight="bold")
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    # Tugas 1 & 3: Kasus uji utama (2, 2) -> (8, 5) + parameter p
    visualisasikan_bresenham(2, 2, 8, 5, warna_piksel="red", judul_tambahan="Kasus Utama")

    # Tugas 2: Uji koordinat (1, 1) -> (7, 6)
    visualisasikan_bresenham(1, 1, 7, 6, warna_piksel="green", judul_tambahan="Uji Koordinat")

    # Tugas 4: Garis kemiringan negatif (8, 5) -> (2, 2)
    visualisasikan_bresenham(8, 5, 2, 2, warna_piksel="purple", judul_tambahan="Kemiringan Negatif")