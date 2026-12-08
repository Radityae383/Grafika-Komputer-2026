import colorsys
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
import numpy as np
from PIL import Image


def hsv_to_rgb(h, s, v):
    """Konversi HSV (h: 0..360, s: 0..1, v: 0..1) ke RGB (0..1)."""
    return colorsys.hsv_to_rgb((h % 360) / 360.0, s, v)


def buat_tekstur_kayu(ukuran=128):
    """Tekstur kayu hangat (diffuse wood)."""
    y, x = np.mgrid[0:ukuran, 0:ukuran] / float(ukuran)
    serat = 0.5 + 0.5 * np.sin(2.0 * np.pi * (y * 5.0 + 0.10 * np.sin(2.0 * np.pi * x * 3.0)))
    rng = np.random.default_rng(11)
    noise = rng.normal(0.0, 0.03, size=(ukuran, ukuran))

    r = np.clip(0.56 + 0.20 * serat + noise, 0.0, 1.0)
    g = np.clip(0.34 + 0.15 * serat + noise * 0.8, 0.0, 1.0)
    b = np.clip(0.16 + 0.07 * serat + noise * 0.5, 0.0, 1.0)
    return np.dstack([r, g, b])


def buat_tekstur_batu(ukuran=128):
    """Tekstur batu berpori abu-abu kecokelatan (stone)."""
    rng = np.random.default_rng(29)
    kasar = rng.uniform(-0.18, 0.18, size=(ukuran // 2, ukuran // 2))
    img = Image.fromarray(np.clip((kasar + 0.5) * 255, 0, 255).astype(np.uint8)).resize(
        (ukuran, ukuran), resample=Image.Resampling.BILINEAR
    )
    pola = (np.array(img, dtype=float) / 255.0) - 0.5

    retak = np.ones((ukuran, ukuran), dtype=float)
    for idx in range(18, ukuran - 10, 28):
        retak[idx : idx + 1, 10 : ukuran - 10] = 0.62

    dasar = np.clip((0.55 + 0.35 * pola) * retak, 0.0, 1.0)
    return np.dstack([dasar * 1.03, dasar, dasar * 0.94])


def buat_tekstur_kain(ukuran=128):
    """Tekstur anyaman kain biru keabu-abuan (fabric)."""
    y, x = np.mgrid[0:ukuran, 0:ukuran]
    tenun = 0.5 * (
        0.5 + 0.5 * np.sin(2.0 * np.pi * x / 3.0) + 0.5 + 0.5 * np.sin(2.0 * np.pi * y / 3.0)
    )
    r = np.clip(0.20 + 0.12 * tenun, 0.0, 1.0)
    g = np.clip(0.32 + 0.16 * tenun, 0.0, 1.0)
    b = np.clip(0.48 + 0.20 * tenun, 0.0, 1.0)
    return np.dstack([r, g, b])


def sample_uv(tekstur, u, v):
    """Mengambil warna RGB tekstur pada koordinat UV (u, v in [0, 1])."""
    h, w, _ = tekstur.shape
    px = int(np.clip(u, 0.0, 1.0) * (w - 1))
    py = int((1.0 - np.clip(v, 0.0, 1.0)) * (h - 1))
    return tekstur[py, px]


def shading_phong_sederhana(
    normal, warna_dasar, arah_cahaya, arah_kamera, ambient_k, diffuse_k, specular_k, shininess
):
    """Menghitung pencahayaan ambient + diffuse + specular highlight pada permukaan."""
    n = normal / (np.linalg.norm(normal) + 1e-9)
    l = arah_cahaya / (np.linalg.norm(arah_cahaya) + 1e-9)
    v = arah_kamera / (np.linalg.norm(arah_kamera) + 1e-9)
    h = (l + v) / (np.linalg.norm(l + v) + 1e-9)

    ndotl = max(0.0, float(np.dot(n, l)))
    ndoth = max(0.0, float(np.dot(n, h)))

    base = np.array(warna_dasar, dtype=float)
    ambient = ambient_k * base
    diffuse = diffuse_k * ndotl * base
    specular = specular_k * (ndoth**shininess) * np.array([1.0, 1.0, 1.0])

    return np.clip(ambient + diffuse + specular, 0.0, 1.0)


def tambah_koleksi_3d(
    ax,
    quads_uv_atau_polos,
    warna_atau_tex,
    mode="material",
    ambient_k=0.25,
    diffuse_k=0.75,
    specular_k=0.2,
    shininess=16.0,
    alpha=1.0,
    edge_alpha=0.25,
):
    """Menambahkan objek ke axes 3D baik menggunakan warna/material maupun texture mapping UV."""
    arah_cahaya = np.array([5.0, -6.0, 8.5], dtype=float)
    arah_kamera = np.array([0.0, -9.0, 4.5], dtype=float)

    polys = []
    colors = []

    for item in quads_uv_atau_polos:
        if mode == "texture":
            vertices, uvs = item
            pts = np.array(vertices, dtype=float)
            uv_arr = np.array(uvs, dtype=float)
            u_mid = float(np.mean(uv_arr[:, 0]))
            v_mid = float(np.mean(uv_arr[:, 1]))
            warna_dasar = sample_uv(warna_atau_tex, u_mid, v_mid)
        else:
            pts = np.array(item, dtype=float)
            warna_dasar = warna_atau_tex

        if len(pts) >= 3:
            normal = np.cross(pts[1] - pts[0], pts[2] - pts[0])
            if np.linalg.norm(normal) < 1e-9:
                normal = np.array([0.0, 0.0, 1.0])
        else:
            normal = np.array([0.0, 0.0, 1.0])

        rgb = shading_phong_sederhana(
            normal, warna_dasar, arah_cahaya, arah_kamera, ambient_k, diffuse_k, specular_k, shininess
        )
        polys.append(pts.tolist())
        colors.append((*rgb, alpha))

    koleksi = Poly3DCollection(
        polys,
        facecolors=colors,
        edgecolors=(0.15, 0.15, 0.15, edge_alpha),
        linewidths=0.3,
    )
    ax.add_collection3d(koleksi)


def bangun_kubus_uv(pusat, ukuran=1.35):
    h = ukuran / 2.0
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
    uv_q = [[0.0, 0.0], [1.0, 0.0], [1.0, 1.0], [0.0, 1.0]]
    return [
        ([v[4], v[5], v[6], v[7]], uv_q),
        ([v[1], v[0], v[3], v[2]], uv_q),
        ([v[5], v[1], v[2], v[6]], uv_q),
        ([v[0], v[4], v[7], v[3]], uv_q),
        ([v[7], v[6], v[2], v[3]], uv_q),
        ([v[0], v[1], v[5], v[4]], uv_q),
    ]


def bangun_bola_uv(pusat, radius=0.82, n_u=18, n_v=12, use_uv=True):
    cx, cy, cz = pusat
    u_vals = np.linspace(0.0, 1.0, n_u + 1)
    v_vals = np.linspace(0.0, 1.0, n_v + 1)
    hasil = []
    for i in range(n_u):
        u1, u2 = u_vals[i], u_vals[i + 1]
        phi1, phi2 = 2.0 * np.pi * u1, 2.0 * np.pi * u2
        for j in range(n_v):
            v1, v2 = v_vals[j], v_vals[j + 1]
            t1, t2 = (v1 - 0.5) * np.pi, (v2 - 0.5) * np.pi

            def titik(phi, theta):
                return [
                    cx + radius * np.cos(theta) * np.cos(phi),
                    cy + radius * np.cos(theta) * np.sin(phi),
                    cz + radius * np.sin(theta),
                ]

            quad = [titik(phi1, t1), titik(phi2, t1), titik(phi2, t2), titik(phi1, t2)]
            if use_uv:
                hasil.append((quad, [[u1, v1], [u2, v1], [u2, v2], [u1, v2]]))
            else:
                hasil.append(quad)
    return hasil


def bangun_silinder(pusat, radius=0.65, tinggi=1.55, n_seg=22):
    cx, cy, cz = pusat
    z0, z1 = cz - tinggi / 2.0, cz + tinggi / 2.0
    ang = np.linspace(0, 2 * np.pi, n_seg, endpoint=False)
    polys = []
    for i in range(n_seg):
        a1, a2 = ang[i], ang[(i + 1) % n_seg]
        x1, y1 = cx + radius * np.cos(a1), cy + radius * np.sin(a1)
        x2, y2 = cx + radius * np.cos(a2), cy + radius * np.sin(a2)
        polys.append([[x1, y1, z0], [x2, y2, z0], [x2, y2, z1], [x1, y1, z1]])
    polys.append([[cx + radius * np.cos(a), cy + radius * np.sin(a), z1] for a in ang])
    return polys


def bangun_cangkir(pusat, radius=0.62, tinggi=1.35, n_seg=20):
    """Membuat objek cangkir/mug dengan badan silinder dan gagang sederhana."""
    cx, cy, cz = pusat
    z0, z1 = cz - tinggi / 2.0, cz + tinggi / 2.0
    ang = np.linspace(0, 2 * np.pi, n_seg, endpoint=False)
    polys = []

    for i in range(n_seg):
        a1, a2 = ang[i], ang[(i + 1) % n_seg]
        x1, y1 = cx + radius * np.cos(a1), cy + radius * np.sin(a1)
        x2, y2 = cx + radius * np.cos(a2), cy + radius * np.sin(a2)
        polys.append([[x1, y1, z0], [x2, y2, z0], [x2, y2, z1], [x1, y1, z1]])

    g_z = np.linspace(z0 + 0.25, z1 - 0.25, 6)
    g_x = cx + radius + 0.35 * np.sin(np.linspace(0, np.pi, 6))
    for k in range(len(g_z) - 1):
        polys.append([
            [g_x[k], cy - 0.06, g_z[k]],
            [g_x[k + 1], cy - 0.06, g_z[k + 1]],
            [g_x[k + 1], cy + 0.06, g_z[k + 1]],
            [g_x[k], cy + 0.06, g_z[k]],
        ])
    return polys


def bangun_alas_kain_uv(z_alas=-0.80):
    """Alas kain persegi panjang dengan koordinat UV."""
    quad = [
        [-6.5, -2.2, z_alas],
        [6.5, -2.2, z_alas],
        [6.5, 2.2, z_alas],
        [-6.5, 2.2, z_alas],
    ]
    uvs = [[0.0, 0.0], [2.0, 0.0], [2.0, 1.0], [0.0, 1.0]]
    return [(quad, uvs)]


def bangun_meja(z_permukaan=-0.82):
    """Permukaan meja kayu di bawah scene."""
    quad = [
        [-7.5, -3.5, z_permukaan - 0.05],
        [7.5, -3.5, z_permukaan - 0.05],
        [7.5, 3.5, z_permukaan - 0.05],
        [-7.5, 3.5, z_permukaan - 0.05],
    ]
    return [quad]


def main():
    tex_kayu = buat_tekstur_kayu(128)
    tex_batu = buat_tekstur_batu(128)
    tex_kain = buat_tekstur_kain(128)

    fig = plt.figure(figsize=(13, 6))
    ax = fig.add_subplot(111, projection="3d")

    # Meja & alas kain (komposisi scene)
    tambah_koleksi_3d(
        ax,
        bangun_meja(-0.82),
        warna_atau_tex=(0.45, 0.27, 0.14),
        mode="material",
        ambient_k=0.35,
        diffuse_k=0.65,
        specular_k=0.1,
        shininess=10.0,
        alpha=1.0,
        edge_alpha=0.1,
    )
    tambah_koleksi_3d(
        ax,
        bangun_alas_kain_uv(-0.80),
        warna_atau_tex=tex_kain,
        mode="texture",
        ambient_k=0.45,
        diffuse_k=0.65,
        specular_k=0.08,
        shininess=12.0,
        alpha=0.85,
        edge_alpha=0.1,
    )

    # 1. Kubus Kayu (Tekstur Wood + Diffuse)
    tambah_koleksi_3d(
        ax,
        bangun_kubus_uv((-5.0, 0.2, -0.10), ukuran=1.40),
        warna_atau_tex=tex_kayu,
        mode="texture",
        ambient_k=0.30,
        diffuse_k=0.80,
        specular_k=0.15,
        shininess=16.0,
        alpha=1.0,
    )

    # 2. Bola Logam (Material Metallic + HSV silver)
    tambah_koleksi_3d(
        ax,
        bangun_bola_uv((-2.8, -0.1, 0.02), radius=0.82, use_uv=False),
        warna_atau_tex=hsv_to_rgb(210, 0.10, 0.86),
        mode="material",
        ambient_k=0.30,
        diffuse_k=0.60,
        specular_k=0.98,
        shininess=110.0,
        alpha=1.0,
    )

    # 3. Silinder Kaca (Material Transparent + RGB biru bening)
    tambah_koleksi_3d(
        ax,
        bangun_silinder((-0.6, 0.1, -0.02), radius=0.62, tinggi=1.55),
        warna_atau_tex=(0.62, 0.86, 0.98),
        mode="material",
        ambient_k=0.25,
        diffuse_k=0.45,
        specular_k=0.85,
        shininess=80.0,
        alpha=0.36,
    )

    # 4. Cangkir Keramik Glossy (Material Glossy + HSV hijau toska/krem)
    tambah_koleksi_3d(
        ax,
        bangun_cangkir((1.6, -0.1, -0.12), radius=0.58, tinggi=1.35),
        warna_atau_tex=hsv_to_rgb(165, 0.35, 0.88),
        mode="material",
        ambient_k=0.28,
        diffuse_k=0.78,
        specular_k=0.75,
        shininess=70.0,
        alpha=1.0,
    )

    # 5. Bola Batu (Tekstur Stone + Permukaan kasar)
    tambah_koleksi_3d(
        ax,
        bangun_bola_uv((3.8, 0.1, 0.02), radius=0.82, use_uv=True),
        warna_atau_tex=tex_batu,
        mode="texture",
        ambient_k=0.30,
        diffuse_k=0.85,
        specular_k=0.12,
        shininess=12.0,
        alpha=1.0,
    )

    # 6. Cangkir Plastik Glossy (Material Glossy + RGB merah)
    tambah_koleksi_3d(
        ax,
        bangun_cangkir((5.6, -0.2, -0.12), radius=0.55, tinggi=1.30),
        warna_atau_tex=(0.88, 0.20, 0.18),
        mode="material",
        ambient_k=0.25,
        diffuse_k=0.82,
        specular_k=0.72,
        shininess=65.0,
        alpha=1.0,
    )

    ax.set_xlim(-6.5, 6.5)
    ax.set_ylim(-2.5, 2.5)
    ax.set_zlim(-1.2, 1.8)
    ax.set_box_aspect((13.0, 5.0, 3.0))
    ax.set_xlabel("X")
    ax.set_ylabel("Y")
    ax.set_zlabel("Z")
    ax.set_title(
        "Mini Project: Material dan Texture Showcase (6 Objek, Material & Texture Mapping)",
        fontsize=11,
        fontweight="bold",
    )
    ax.view_init(elev=17, azim=-78)

    plt.tight_layout()
    plt.savefig("mini_project_material_texture_showcase.png", dpi=220)
    plt.show()


if __name__ == "__main__":
    main()