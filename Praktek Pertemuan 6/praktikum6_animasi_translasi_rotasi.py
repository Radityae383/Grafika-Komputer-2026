import matplotlib.animation as animation
import matplotlib.patches as patches
import matplotlib.pyplot as plt
import numpy as np

# --- KONFIGURASI KECEPATAN ---
DX_PER_FRAME = 0.12          # Kecepatan translasi bola per frame
D_THETA_DEG = 8.0          # Kecepatan rotasi roda per frame (derajat)

# Inisialisasi figure dan axis
fig, ax = plt.subplots(figsize=(8, 4.5))
ax.set_xlim(0, 13)
ax.set_ylim(-1, 4.5)
ax.set_aspect("equal")
ax.axis("off")

# Judul pada animasi (sesuai Tugas Praktikum)
ax.set_title("Translasi dan Rotasi", fontsize=13, fontweight="bold", pad=10)

# --- 1. OBJEK BOLA (TRANSLASI) ---
bola, = ax.plot(0, 2, "o", color="red", markersize=20, zorder=5)

# --- 2. OBJEK RODA (ROTASI) ---
PUSAT_X, PUSAT_Y = 8.5, 2.0
R_BAN = 1.45
R_VELG = 1.05

# Ban luar (lingkaran gelap tebal)
ban_luar = patches.Circle((PUSAT_X, PUSAT_Y), R_BAN, facecolor="#222222", edgecolor="#111111", linewidth=2, zorder=1)
ax.add_patch(ban_luar)

# Velg oranye
velg = patches.Circle((PUSAT_X, PUSAT_Y), R_VELG, facecolor="#FFA500", edgecolor="#CC7A00", linewidth=2, zorder=2)
ax.add_patch(velg)

# Jari-jari velg (6 palang) yang akan berotasi
jumlah_palang = 6
sudut_palang_awal = np.linspace(0, 2 * np.pi, jumlah_palang, endpoint=False)
palang_lines = []
for _ in range(jumlah_palang):
    line, = ax.plot([], [], color="#E68A00", linewidth=4.5, solid_capstyle="round", zorder=3)
    palang_lines.append(line)

# Gear / hub tengah yang juga berotasi
gear_points, = ax.plot([], [], "o-", color="#2C3E50", linewidth=2, markersize=5, zorder=4)
pusat_hub = patches.Circle((PUSAT_X, PUSAT_Y), 0.25, facecolor="#27AE60", edgecolor="#111111", linewidth=1.5, zorder=5)
ax.add_patch(pusat_hub)

sudut_gear_awal = np.linspace(0, 2 * np.pi, 13)[:-1]
theta_deg = 0.0


def update(frame):
    global theta_deg

    # Translasi bola (bergerak dari kiri ke kanan)
    x_bola = frame * DX_PER_FRAME
    bola.set_data([x_bola], [2.0])

    # Rotasi roda (berputar di tempat sebesar theta)
    theta_deg = (theta_deg + D_THETA_DEG) % 360.0
    theta_rad = np.deg2rad(theta_deg)

    # Update posisi 6 palang velg
    for i, sudut_awal in enumerate(sudut_palang_awal):
        sudut_kini = sudut_awal + theta_rad
        x_ujung = PUSAT_X + R_VELG * np.cos(sudut_kini)
        y_ujung = PUSAT_Y + R_VELG * np.sin(sudut_kini)
        palang_lines[i].set_data([PUSAT_X, x_ujung], [PUSAT_Y, y_ujung])

    # Update posisi gear tengah
    xg = PUSAT_X + 0.52 * np.cos(sudut_gear_awal + theta_rad)
    yg = PUSAT_Y + 0.52 * np.sin(sudut_gear_awal + theta_rad)
    gear_points.set_data(xg, yg)

    return [bola, gear_points, *palang_lines]


ani = animation.FuncAnimation(
    fig,
    update,
    frames=100,
    interval=30,
    blit=True,
)

plt.tight_layout()
plt.show()