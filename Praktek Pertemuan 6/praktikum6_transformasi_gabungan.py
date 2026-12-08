import matplotlib.animation as animation
import matplotlib.pyplot as plt
import numpy as np

# --- KONFIGURASI TUGAS PRAKTIKUM ---
# Pilihan urutan: "S-R-T" (Scaling -> Rotasi -> Translasi) atau "R-T-S" (Rotasi -> Translasi -> Scaling)
URUTAN_TRANSFORMASI = "S-R-T"
# Pilihan objek: "rumah" atau "pesawat"
JENIS_OBJEK = "rumah"


def buat_objek(jenis="rumah"):
    """Mengembalikan array titik koordinat 2D tertutup untuk objek yang dipilih."""
    if jenis == "pesawat":
        # Siluet pesawat 2D sederhana (hidung di kanan, ekor di kiri)
        return np.array([
            [-2.0, 0.0],
            [-1.2, 0.2],
            [-1.8, 1.1],
            [-0.9, 1.1],
            [-0.2, 0.3],
            [1.3, 0.3],
            [2.2, 0.0],
            [1.3, -0.3],
            [-0.2, -0.3],
            [-0.9, -1.1],
            [-1.8, -1.1],
            [-1.2, -0.2],
            [-2.0, 0.0],
        ], dtype=float)

    # Default: rumah sederhana (badan + atap)
    return np.array([
        [0.0, 0.0],
        [2.0, 0.0],
        [2.0, 1.2],
        [2.3, 1.2],
        [1.0, 2.2],
        [-0.3, 1.2],
        [0.0, 1.2],
        [0.0, 0.0],
    ], dtype=float)


def matriks_scaling(sx, sy):
    return np.array([
        [sx, 0.0, 0.0],
        [0.0, sy, 0.0],
        [0.0, 0.0, 1.0],
    ], dtype=float)


def matriks_rotasi(theta_rad):
    c, s = np.cos(theta_rad), np.sin(theta_rad)
    return np.array([
        [c, -s, 0.0],
        [s, c, 0.0],
        [0.0, 0.0, 1.0],
    ], dtype=float)


def matriks_translasi(dx, dy):
    return np.array([
        [1.0, 0.0, dx],
        [0.0, 1.0, dy],
        [0.0, 0.0, 1.0],
    ], dtype=float)


def transform(P, s, theta, dx, dy, urutan="S-R-T"):
    """Menerapkan transformasi gabungan menggunakan koordinat homogen."""
    S = matriks_scaling(s, s)
    R = matriks_rotasi(theta)
    T = matriks_translasi(dx, dy)

    # Urutan perkalian matriks: M_gabungan * titik_kolom
    if urutan == "R-T-S":
        M = S @ T @ R
    else:
        # Default modul: Scaling -> Rotasi -> Translasi => P_new = T * R * S * P
        M = T @ R @ S

    ones = np.ones((P.shape[0], 1))
    P_h = np.hstack([P, ones])  # bentuk (N, 3)
    P_new = (M @ P_h.T).T
    return P_new[:, :2]


def main():
    objek_awal = buat_objek(JENIS_OBJEK)

    fig, ax = plt.subplots(figsize=(7.5, 6))
    ax.set_xlim(-3, 7)
    ax.set_ylim(-3, 6)
    ax.set_aspect("equal")
    ax.grid(True, linestyle="--", alpha=0.5)
    ax.axhline(0, color="#888888", linewidth=1)
    ax.axvline(0, color="#888888", linewidth=1)
    ax.set_xlabel("X")
    ax.set_ylabel("Y")

    # Objek bayangan awal (transparan) sebagai referensi posisi awal
    ax.plot(objek_awal[:, 0], objek_awal[:, 1], "--", color="#AAAAAA", linewidth=1.2, label="Objek Awal (P)")

    # Objek utama yang dianimasikan
    garis_objek, = ax.plot([], [], "o-", color="#C0392B", linewidth=2.5, markersize=5, label="Objek Tertransformasi")
    isian_objek = ax.fill([], [], color="#F39C12", alpha=0.35)[0]

    info_teks = ax.text(
        -2.7,
        5.3,
        "",
        fontsize=9.5,
        bbox=dict(boxstyle="round,pad=0.4", facecolor="#F8F9F9", edgecolor="#CCCCCC"),
    )

    ax.set_title(
        f"Animasi Transformasi Gabungan ({URUTAN_TRANSFORMASI}) - {JENIS_OBJEK.capitalize()}",
        fontsize=11,
        fontweight="bold",
    )
    ax.legend(loc="lower right")

    total_frames = 60

    def update(frame):
        # Faktor progres 0.0 -> 1.0 selama 60 frame
        t = frame / total_frames

        # Parameter bertahap sesuai modul: scaling (1.0 -> 0.8), rotasi (0 -> 30 deg), translasi (+3, +1)
        s = 1.0 - 0.2 * t
        theta_deg = 30.0 * t
        theta = np.deg2rad(theta_deg)
        dx = 3.0 * t
        dy = 1.0 * t

        P_baru = transform(objek_awal, s=s, theta=theta, dx=dx, dy=dy, urutan=URUTAN_TRANSFORMASI)

        garis_objek.set_data(P_baru[:, 0], P_baru[:, 1])
        isian_objek.set_xy(P_baru)

        info_teks.set_text(
            f"Frame: {frame}/{total_frames} | Urutan: {URUTAN_TRANSFORMASI}\n"
            f"Scale: {s:.2f}x | Rotasi: {theta_deg:.1f}° | Translasi: ({dx:.2f}, {dy:.2f})"
        )

        return garis_objek, isian_objek, info_teks

    ani = animation.FuncAnimation(
        fig,
        update,
        frames=total_frames + 1,
        interval=40,
        blit=False,
        repeat=True,
    )

    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    main()