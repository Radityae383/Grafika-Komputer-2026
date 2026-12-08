import colorsys
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
import numpy as np


def hsv_to_rgb(h, s, v):
    """Konversi HSV (h: 0..360, s: 0..1, v: 0..1) ke RGB (0..1)."""
    return colorsys.hsv_to_rgb((h % 360) / 360.0, s, v)


def shading_lambert_specular(normal, arah_cahaya, arah_kamera, warna_dasar, diffuse_k, specular_k, shininess):
    """Menghitung warna akhir piksel/permukaan berdasarkan model pencahayaan diffuse + specular."""
    n = normal / np.linalg.norm(normal)
    l = arah_cahaya / np.linalg.norm(arah_cahaya)
    v = arah_kamera / np.linalg.norm(arah_kamera)
    h = (l + v) / np.linalg.norm(l + v)

    ndotl = max(0.0, float(np.dot(n, l)))
    ndoth = max(0.0, float(np.dot(n, h)))

    # Komponen ambient kecil + diffuse + specular highlight
    ambient = 0.20 * np.array(warna_dasar)
    diffuse = diffuse_k * ndotl * np.array(warna_dasar)
    specular = specular_k * (ndoth ** shininess) * np.array([1.0, 1.0, 1.0])

    rgb = np.clip(ambient + diffuse + specular, 0.0, 1.0)
    return tuple(rgb)


def mesh_bola(pusat, r=0.85, n_u=18, n_v=12):
    u = np.linspace(0, 2 * np.pi, n_u, endpoint=False)
    v = np.linspace(-np.pi / 2, np.pi / 2, n_v)
    polys = []
    for i in range(n_u):
        u1, u2 = u[i], u[(i + 1) % n_u]
        for j in range(n_v - 1):
            v1, v2 = v[j], v[j + 1]
            p1 = [pusat[0] + r * np.cos(v1) * np.cos(u1), pusat[1] + r * np.cos(v1) * np.sin(u1), pusat[2] + r * np.sin(v1)]
            p2 = [pusat[0] + r * np.cos(v1) * np.cos(u2), pusat[1] + r * np.cos(v1) * np.sin(u2), pusat[2] + r * np.sin(v1)]
            p3 = [pusat[0] + r * np.cos(v2) * np.cos(u2), pusat[1] + r * np.cos(v2) * np.sin(u2), pusat[2] + r * np.sin(v2)]
            p4 = [pusat[0] + r * np.cos(v2) * np.cos(u1), pusat[1] + r * np.cos(v2) * np.sin(u1), pusat[2] + r * np.sin(v2)]
            polys.append([p1, p2, p3, p4])
    return polys


def mesh_kubus(pusat, s=1.35):
    h = s / 2.0
    cx, cy, cz = pusat
    v = np.array([
        [cx - h, cy - h, cz - h],
        [cx + h, cy - h, cz - h],
        [cx + h, cy + h, cz - h],
        [cx - h, cy + h, cz - h],
        [cx - h, cy - h, cz + h],
        [cx + h, cy - h, cz + h],
        [cx + h, cy + h, cz + h],
        [cx - h, cy + h, cz + h],
    ])
    idx = [
        [0, 1, 2, 3],
        [4, 5, 6, 7],
        [0, 1, 5, 4],
        [2, 3, 7, 6],
        [1, 2, 6, 5],
        [0, 3, 7, 4],
    ]
    return [[v[k].tolist() for k in f] for f in idx]


def mesh_silinder(pusat, r=0.65, tinggi=1.55, n_seg=20):
    cx, cy, cz = pusat
    z0, z1 = cz - tinggi / 2.0, cz + tinggi / 2.0
    ang = np.linspace(0, 2 * np.pi, n_seg, endpoint=False)
    polys = []
    for i in range(n_seg):
        a1, a2 = ang[i], ang[(i + 1) % n_seg]
        x1, y1 = cx + r * np.cos(a1), cy + r * np.sin(a1)
        x2, y2 = cx + r * np.cos(a2), cy + r * np.sin(a2)
        polys.append([[x1, y1, z0], [x2, y2, z0], [x2, y2, z1], [x1, y1, z1]])
    polys.append([[cx + r * np.cos(a), cy + r * np.sin(a), z1] for a in ang])
    return polys


def mesh_kerucut(pusat, r=0.80, tinggi=1.65, n_seg=20):
    cx, cy, cz = pusat
    z_alas, z_puncak = cz - tinggi / 2.0, cz + tinggi / 2.0
    puncak = [cx, cy, z_puncak]
    ang = np.linspace(0, 2 * np.pi, n_seg, endpoint=False)
    polys = []
    for i in range(n_seg):
        a1, a2 = ang[i], ang[(i + 1) % n_seg]
        p1 = [cx + r * np.cos(a1), cy + r * np.sin(a1), z_alas]
        p2 = [cx + r * np.cos(a2), cy + r * np.sin(a2), z_alas]
        polys.append([p1, p2, puncak])
    polys.append([[cx + r * np.cos(a), cy + r * np.sin(a), z_alas] for a in ang])
    return polys


def tambah_objek_bermaterial(ax, polys, warna_rgb, diffuse_k=0.8, specular_k=0.2, shininess=16.0, alpha=1.0):
    arah_cahaya = np.array([4.0, -5.0, 8.0])
    arah_kamera = np.array([0.0, -8.0, 4.0])

    face_colors = []
    for poly in polys:
        pts = np.array(poly, dtype=float)
        if len(pts) >= 3:
            v1 = pts[1] - pts[0]
            v2 = pts[2] - pts[0]
            normal = np.cross(v1, v2)
            if np.linalg.norm(normal) < 1e-9:
                normal = np.array([0.0, 0.0, 1.0])
        else:
            normal = np.array([0.0, 0.0, 1.0])

        rgb = shading_lambert_specular(
            normal, arah_cahaya, arah_kamera, warna_rgb, diffuse_k, specular_k, shininess
        )
        face_colors.append((*rgb, alpha))

    koleksi = Poly3DCollection(
        polys,
        facecolors=face_colors,
        edgecolors=(0.15, 0.15, 0.15, min(1.0, alpha + 0.15)),
        linewidths=0.35,
    )
    ax.add_collection3d(koleksi)


def main():
    fig = plt.figure(figsize=(12, 5.5))
    ax = fig.add_subplot(111, projection="3d")

    # 1. Bola Plastik (matte - RGB)
    tambah_objek_bermaterial(
        ax, mesh_bola((-5.2, 0.0, 0.0), r=0.85),
        warna_rgb=(0.90, 0.22, 0.18), diffuse_k=0.85, specular_k=0.05, shininess=6.0, alpha=1.0
    )

    # 2. Bola Logam (metallic - HSV konversi ke RGB)
    tambah_objek_bermaterial(
        ax, mesh_bola((-2.6, 0.0, 0.0), r=0.85),
        warna_rgb=hsv_to_rgb(210, 0.12, 0.85), diffuse_k=0.65, specular_k=0.95, shininess=90.0, alpha=1.0
    )

    # 3. Kubus Kaca (transparan - RGB)
    tambah_objek_bermaterial(
        ax, mesh_kubus((0.0, 0.0, 0.0), s=1.35),
        warna_rgb=(0.60, 0.85, 0.98), diffuse_k=0.50, specular_k=0.80, shininess=70.0, alpha=0.38
    )

    # 4. Silinder Kayu (diffuse - HSV konversi ke RGB)
    tambah_objek_bermaterial(
        ax, mesh_silinder((2.6, 0.0, 0.0), r=0.65, tinggi=1.55),
        warna_rgb=hsv_to_rgb(28, 0.65, 0.68), diffuse_k=0.90, specular_k=0.15, shininess=14.0, alpha=1.0
    )

    # 5. Kerucut Plastik (glossy - HSV konversi ke RGB)
    tambah_objek_bermaterial(
        ax, mesh_kerucut((5.2, 0.0, 0.0), r=0.80, tinggi=1.65),
        warna_rgb=hsv_to_rgb(215, 0.85, 0.92), diffuse_k=0.80, specular_k=0.70, shininess=60.0, alpha=1.0
    )

    ax.set_xlim(-6.5, 6.5)
    ax.set_ylim(-2.5, 2.5)
    ax.set_zlim(-2.0, 2.0)
    ax.set_box_aspect((13, 5, 4))
    ax.set_xlabel("X")
    ax.set_ylabel("Y")
    ax.set_zlabel("Z")
    ax.set_title("Praktikum 9: Material dan Warna Objek (Matte, Metallic, Transparan, Diffuse, Glossy)", fontsize=11, fontweight="bold")
    ax.view_init(elev=18, azim=-75)

    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    main()