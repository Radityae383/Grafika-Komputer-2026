import matplotlib
import matplotlib.animation as animation
import matplotlib.patches as patches
import matplotlib.pyplot as plt
import numpy as np

# Coba pakai backend GUI agar window muncul saat di-run
for backend in ("TkAgg", "Qt5Agg", "WXAgg"):
    try:
        matplotlib.use(backend, force=True)
        break
    except Exception:
        pass

FPS = 30
DURASI_DETIK = 6
TOTAL_FRAMES = FPS * DURASI_DETIK  # 180 frame (6 detik pada 30 FPS)
INTERVAL_MS = int(1000 / FPS)

ani = None  # Menjaga referensi animasi tetap hidup


def main():
    global ani
    print("Menjalankan animasi 3-in-1...")

    fig, axes = plt.subplots(1, 3, figsize=(13, 4.2))
    fig.suptitle("Mini Project Animasi 2D: Mobil, Kincir & Bola Memantul", fontsize=12, fontweight="bold")

    # =========================================================
    # 1. MOBIL BERGERAK (TRANSLASI)
    # =========================================================
    ax1 = axes[0]
    ax1.set_xlim(0, 10)
    ax1.set_ylim(0, 6)
    ax1.set_facecolor("#D6EAF8")
    ax1.set_xticks([])
    ax1.set_yticks([])
    ax1.set_title("Mobil Bergerak (Translasi)", fontsize=10, fontweight="bold")

    # Jalan & rumput
    ax1.fill_between([0, 10], 0, 1.5, color="#58D68D")
    ax1.fill_between([0, 10], 1.5, 3.2, color="#566573")
    ax1.plot([0, 10], [2.35, 2.35], "--", color="white", linewidth=1.5)

    # Badan mobil & roda (akan ditranslasikan di sumbu X)
    bodi_mobil = patches.FancyBboxPatch(
        (0, 2.5), 2.2, 0.85, boxstyle="round,pad=0.1,rounding_size=0.2",
        facecolor="#E74C3C", edgecolor="#78281F", linewidth=1.5
    )
    atap_mobil = patches.Polygon(
        [[0.45, 3.35], [0.8, 4.0], [1.55, 4.0], [1.9, 3.35]],
        closed=True, facecolor="#E74C3C", edgecolor="#78281F", linewidth=1.5
    )
    roda1_mobil = patches.Circle((0.55, 2.45), 0.35, facecolor="#212F3D", edgecolor="black")
    roda2_mobil = patches.Circle((1.65, 2.45), 0.35, facecolor="#212F3D", edgecolor="black")

    ax1.add_patch(bodi_mobil)
    ax1.add_patch(atap_mobil)
    ax1.add_patch(roda1_mobil)
    ax1.add_patch(roda2_mobil)

    # =========================================================
    # 2. KINCIR BERPUTAR (ROTASI)
    # =========================================================
    ax2 = axes[1]
    ax2.set_xlim(-5, 5)
    ax2.set_ylim(-5, 5)
    ax2.set_aspect("equal")
    ax2.set_facecolor("#D6EAF8")
    ax2.set_xticks([])
    ax2.set_yticks([])
    ax2.set_title("Kincir Berputar (Rotasi)", fontsize=10, fontweight="bold")

    ax2.fill_between([-5, 5], -5, -2.5, color="#58D68D")
    menara_kincir = patches.Polygon(
        [[-1.2, -2.6], [1.2, -2.6], [0.75, 0.8], [-0.75, 0.8]],
        closed=True, facecolor="#F5CBA7", edgecolor="#7E5109", linewidth=1.5
    )
    atap_kincir = patches.Polygon(
        [[-0.95, 0.8], [0.95, 0.8], [0.0, 1.8]],
        closed=True, facecolor="#C0392B", edgecolor="#641E16", linewidth=1.5
    )
    ax2.add_patch(menara_kincir)
    ax2.add_patch(atap_kincir)

    pusat_kincir = (0.0, 0.5)
    panjang_baling = 2.8
    baling_lines = []
    for _ in range(4):
        line, = ax2.plot([], [], color="#8E44AD", linewidth=5, solid_capstyle="round")
        baling_lines.append(line)
    poros = patches.Circle(pusat_kincir, 0.25, facecolor="#F1C40F", edgecolor="black", zorder=5)
    ax2.add_patch(poros)

    # =========================================================
    # 3. BOLA MEMANTUL (TRANSLASI + SCALING)
    # =========================================================
    ax3 = axes[2]
    ax3.set_xlim(0, 10)
    ax3.set_ylim(0, 6)
    ax3.set_facecolor("#D6EAF8")
    ax3.set_xticks([])
    ax3.set_yticks([])
    ax3.set_title("Bola Memantul (Translasi + Scaling)", fontsize=10, fontweight="bold")

    ax3.fill_between([0, 10], 0, 1.2, color="#82E0AA")
    ax3.plot([0, 10], [1.2, 1.2], color="#1E8449", linewidth=2)

    bola_pantul = patches.Circle((1.2, 1.8), radius=0.65, facecolor="#E67E22", edgecolor="#7E5109", linewidth=1.5)
    ax3.add_patch(bola_pantul)

    sudut_baling_awal = np.linspace(0, 2 * np.pi, 4, endpoint=False)

    def update(frame):
        t = frame / TOTAL_FRAMES  # 0.0 -> 1.0

        # 1. Translasi mobil dari kiri ke kanan (looping mulus)
        x_mobil = -2.2 + 12.2 * ((t * 1.5) % 1.0)
        bodi_mobil.set_x(x_mobil)
        atap_mobil.set_xy([
            [x_mobil + 0.45, 3.35],
            [x_mobil + 0.80, 4.00],
            [x_mobil + 1.55, 4.00],
            [x_mobil + 1.90, 3.35],
        ])
        roda1_mobil.center = (x_mobil + 0.55, 2.45)
        roda2_mobil.center = (x_mobil + 1.65, 2.45)

        # 2. Rotasi baling-baling kincir
        theta = np.deg2rad(frame * 6.0)
        for i, sudut_0 in enumerate(sudut_baling_awal):
            sudut_kini = sudut_0 + theta
            x_ujung = pusat_kincir[0] + panjang_baling * np.cos(sudut_kini)
            y_ujung = pusat_kincir[1] + panjang_baling * np.sin(sudut_kini)
            baling_lines[i].set_data([pusat_kincir[0], x_ujung], [pusat_kincir[1], y_ujung])

        # 3. Bola memantul: Translasi (gerak parabola) + Scaling (squash & stretch saat dekat lantai)
        fase_pantul = (t * 2.0) % 1.0  # 2 pantulan selama durasi
        x_bola = 1.0 + 8.0 * fase_pantul
        tinggi_pantul = abs(np.sin(np.pi * fase_pantul)) * 3.2
        y_bola = 1.85 + tinggi_pantul

        # Efek scaling: sedikit memipih saat menyentuh lantai (tinggi_pantul mendekati 0)
        efek_pipih = max(0.0, 1.0 - (tinggi_pantul / 0.6))
        skala_x = 1.0 + 0.25 * efek_pipih
        skala_y = 1.0 - 0.25 * efek_pipih

        bola_pantul.center = (x_bola, y_bola)
        bola_pantul.width = 1.3 * skala_x
        bola_pantul.height = 1.3 * skala_y

        return [bodi_mobil, atap_mobil, roda1_mobil, roda2_mobil, *baling_lines, bola_pantul]

    update(0)
    ani = animation.FuncAnimation(
        fig,
        update,
        frames=TOTAL_FRAMES + 1,
        interval=INTERVAL_MS,
        blit=False,
        repeat=True,
    )

    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    main()