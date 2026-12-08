import matplotlib.pyplot as plt
import numpy as np


def dda_line(x1, y1, x2, y2):
    """Menghitung koordinat piksel menggunakan algoritma DDA."""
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


def bresenham_line(x1, y1, x2, y2):
    """Menghitung koordinat piksel menggunakan algoritma Bresenham."""
    pixels = []
    dx = x2 - x1
    dy = y2 - y1
    p = 2 * dy - dx
    x, y = x1, y1

    pixels.append((x, y))
    for _ in range(dx):
        if p < 0:
            x = x + 1
            p = p + 2 * dy
        else:
            x = x + 1
            y = y + 1
            p = p + 2 * dy - 2 * dx
        pixels.append((x, y))

    return pixels


def verifikasi_dan_visualisasi(x1, y1, x2, y2, manual_dda=None, manual_bresenham=None):
    """Memverifikasi output DDA & Bresenham terhadap hasil manual dan menampilkan plot."""
    pixels_dda = dda_line(x1, y1, x2, y2)
    pixels_bres = bresenham_line(x1, y1, x2, y2)

    print(f"=== Verifikasi Garis ({x1}, {y1}) -> ({x2}, {y2}) ===")
    print(f"{'k':<3} | {'DDA Program':<14} | {'Bresenham Program':<18} | {'Cocok Manual?':<14}")
    print("-" * 58)

    maks_langkah = max(len(pixels_dda), len(pixels_bres))
    for k in range(maks_langkah):
        p_dda = str(pixels_dda[k]) if k < len(pixels_dda) else "-"
        p_bre = str(pixels_bres[k]) if k < len(pixels_bres) else "-"

        cocok_dda = (manual_dda is None) or (k < len(manual_dda) and pixels_dda[k] == manual_dda[k])
        cocok_bre = (manual_bresenham is None) or (
            k < len(manual_bresenham) and pixels_bres[k] == manual_bresenham[k]
        )
        status = "YA" if (cocok_dda and cocok_bre) else "TIDAK"

        print(f"{k:<3} | {p_dda:<14} | {p_bre:<18} | {status:<14}")

    if manual_dda is not None:
        print(f"\nVerifikasi total DDA vs Manual       : {pixels_dda == manual_dda}")
    if manual_bresenham is not None:
        print(f"Verifikasi total Bresenham vs Manual: {pixels_bres == manual_bresenham}")

    # Visualisasi berdampingan: Hasil DDA (kiri) & Hasil Bresenham (kanan)
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.8))

    data_plot = [
        (axes[0], pixels_dda, "Hasil DDA (Program)", "Piksel DDA"),
        (axes[1], pixels_bres, "Hasil Bresenham (Program)", "Piksel Bresenham"),
    ]

    for ax, pixels, judul, label_piksel in data_plot:
        x_vals, y_vals = zip(*pixels)
        ax.plot([x1, x2], [y1, y2], "b--", linewidth=1.2, label="Garis ideal")
        ax.scatter(x_vals, y_vals, c="red", s=95, marker="s", label=label_piksel, zorder=3)

        for px, py in pixels:
            ax.annotate(
                f"({px}, {py})",
                (px, py),
                textcoords="offset points",
                xytext=(4, 5),
                fontsize=8.5,
                fontweight="bold",
                color="#222222",
            )

        ax.set_xticks(range(0, 10))
        ax.set_yticks(range(0, 8))
        ax.set_xlim(-0.5, 9.5)
        ax.set_ylim(-0.5, 7.5)
        ax.set_xlabel("X")
        ax.set_ylabel("Y")
        ax.set_title(judul, fontsize=11, fontweight="bold")
        ax.grid(True, linestyle="--", alpha=0.5)
        ax.legend(loc="upper left")

    plt.suptitle(f"Perbandingan Algoritma Garis: ({x1}, {y1}) ke ({x2}, {y2})", fontsize=12, fontweight="bold")
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    # Data hasil perhitungan manual dari modul untuk (2, 2) -> (8, 5)
    hasil_manual_dda = [(2, 2), (3, 3), (4, 3), (5, 4), (6, 4), (7, 5), (8, 5)]
    hasil_manual_bresenham = [(2, 2), (3, 3), (4, 3), (5, 4), (6, 4), (7, 5), (8, 5)]

    verifikasi_dan_visualisasi(
        2,
        2,
        8,
        5,
        manual_dda=hasil_manual_dda,
        manual_bresenham=hasil_manual_bresenham,
    )