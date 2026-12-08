import matplotlib.pyplot as plt
import matplotlib.patches as patches

def buat_polygon_tertutup(titik_list):
    """Menutup daftar titik [(x1, y1), (x2, y2), ...] dan memisahkannya jadi xs, ys."""
    tertutup = titik_list + [titik_list[0]]
    xs = [p[0] for p in tertutup]
    ys = [p[1] for p in tertutup]
    return xs, ys

def gambar_jendela_kotak(ax, x_min, x_max, y_min, y_max, warna_kaca="#F9E71E", warna_bingkai="#222222"):
    """Menggambar jendela persegi dengan bingkai luar dan palang silang di tengah."""
    # Isi kaca jendela menggunakan fill()
    jx, jy = buat_polygon_tertutup([
        (x_min, y_min),
        (x_max, y_min),
        (x_max, y_max),
        (x_min, y_max),
    ])
    ax.fill(jx, jy, color=warna_kaca, zorder=3)

    # Bingkai luar menggunakan plot()
    ax.plot(jx, jy, color=warna_bingkai, linewidth=2.5, zorder=4)

    # Garis pembagi horizontal & vertikal (palang jendela)
    mid_x = (x_min + x_max) / 2
    mid_y = (y_min + y_max) / 2
    ax.plot([x_min, x_max], [mid_y, mid_y], color=warna_bingkai, linewidth=2, zorder=4)
    ax.plot([mid_x, mid_x], [y_min, y_max], color=warna_bingkai, linewidth=2, zorder=4)

def main():
    fig, ax = plt.subplots(figsize=(8, 6))

    # --- 1. BADAN RUMAH (4 sudut koordinat) ---
    badan_rumah = [
        (1.0, 0.0),  # Kiri bawah
        (9.0, 0.0),  # Kanan bawah
        (9.0, 4.2),  # Kanan atas
        (1.0, 4.2),  # Kiri atas
    ]
    bx, by = buat_polygon_tertutup(badan_rumah)
    ax.fill(bx, by, color="#F3EFEA", zorder=1)
    ax.plot(bx, by, color="#222222", linewidth=2.5, zorder=2)

    # --- 2. CEROBONG ASAP (di area kanan atap) ---
    cerobong = [
        (7.2, 5.2),
        (8.1, 5.2),
        (8.1, 7.2),
        (7.2, 7.2),
    ]
    cx, cy = buat_polygon_tertutup(cerobong)
    ax.fill(cx, cy, color="#B8292F", zorder=1)
    ax.plot(cx, cy, color="#222222", linewidth=2.5, zorder=2)

    # Topi/bibir atas cerobong
    topi_cerobong = [
        (7.0, 7.2),
        (8.3, 7.2),
        (8.3, 7.5),
        (7.0, 7.5),
    ]
    tcx, tcy = buat_polygon_tertutup(topi_cerobong)
    ax.fill(tcx, tcy, color="#E6DFD5", zorder=2)
    ax.plot(tcx, tcy, color="#222222", linewidth=2, zorder=3)

    # --- 3. ATAP RUMAH (3 titik utama + ketebalan atap) ---
    # Segitiga atap utama
    atap_utama = [
        (0.5, 4.2),  # Kiri bawah atap
        (9.5, 4.2),  # Kanan bawah atap
        (5.0, 7.0),  # Puncak atap
    ]
    ax_x, ax_y = buat_polygon_tertutup(atap_utama)
    ax.fill(ax_x, ax_y, color="#E8E2D8", zorder=1)

    # List tepi atap merah tebal (memberi efek ketebalan atap)
    tepi_atap = [
        (0.4, 4.15),
        (5.0, 7.05),
        (9.6, 4.15),
        (9.35, 4.55),
        (5.0, 7.3),
        (0.65, 4.55),
    ]
    tx, ty = buat_polygon_tertutup(tepi_atap)
    ax.fill(tx, ty, color="#C62828", zorder=3)
    ax.plot(tx, ty, color="#222222", linewidth=2.5, zorder=4)

    # --- 4. PINTU ---
    pintu = [
        (4.3, 0.0),
        (5.7, 0.0),
        (5.7, 2.8),
        (4.3, 2.8),
    ]
    px, py = buat_polygon_tertutup(pintu)
    ax.fill(px, py, color="#A52A2A", zorder=2)
    ax.plot(px, py, color="#222222", linewidth=2.5, zorder=3)

    # Gagang pintu kuning
    gagang_pintu = patches.Circle((4.65, 1.1), radius=0.14, facecolor="#F9E71E", edgecolor="#222222", linewidth=1.5, zorder=4)
    ax.add_patch(gagang_pintu)

    # --- 5. JENDELA (Kiri bawah, Kanan bawah, dan Loteng/Atas) ---
    gambar_jendela_kotak(ax, 1.8, 3.2, 1.4, 2.6)   # Jendela kiri bawah
    gambar_jendela_kotak(ax, 6.4, 7.8, 1.4, 2.6)   # Jendela kanan bawah
    gambar_jendela_kotak(ax, 4.3, 5.7, 4.0, 5.2)   # Jendela bagian atas/loteng

    # --- PENGATURAN SUMBU X, Y DAN GRID ---
    ax.set_xlim(-0.5, 10.5)
    ax.set_ylim(-0.5, 8.5)
    ax.set_aspect("equal")

    ax.set_xticks(range(0, 11))
    ax.set_yticks(range(0, 9))
    ax.grid(True, linestyle="-", linewidth=0.5, color="#D8D8D8", zorder=0)

    # Menghilangkan garis bingkai atas & kanan agar menyerupai panah sumbu X & Y
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_position(("data", 0))
    ax.spines["bottom"].set_position(("data", 0))

    # Menambahkan tanda panah di ujung sumbu X dan Y
    ax.plot(10.5, 0, ">k", clip_on=False)
    ax.plot(0, 8.5, "^k", clip_on=False)
    ax.text(10.65, 0.0, "X", fontsize=11, fontweight="bold", va="center")
    ax.text(0.0, 8.65, "Y", fontsize=11, fontweight="bold", ha="center")

    plt.title("Mini Project: Menggambar Rumah dari Koordinat", fontsize=12, fontweight="bold", pad=15)
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    main()