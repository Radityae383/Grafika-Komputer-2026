import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
import numpy as np
from PIL import Image


def buat_tekstur_kayu(ukuran=128):
    """Membuat gambar tekstur serat kayu secara prosedural (RGB 0..1)."""
    y, x = np.mgrid[0:ukuran, 0:ukuran] / float(ukuran)
    gelombang = np.sin(2.0 * np.pi * (y * 6.0 + 0.12 * np.sin(2.0 * np.pi * x * 3.0)))
    serat = 0.5 + 0.5 * gelombang
    rng = np.random.default_rng(42)
    noise = rng.normal(0.0, 0.04, size=(ukuran, ukuran))

    r = np.clip(0.58 + 0.22 * serat + noise, 0.0, 1.0)
    g = np.clip(0.36 + 0.16 * serat + noise * 0.8, 0.0, 1.0)
    b = np.clip(0.18 + 0.08 * serat + noise * 0.5, 0.0, 1.0)
    return np.dstack([r, g, b])


def buat_tekstur_bata(ukuran=128):
    """Membuat gambar tekstur susunan bata merah + nat abu-abu (RGB 0..1)."""
    tex = np.zeros((ukuran, ukuran, 3), dtype=float)
    # Warna nat / semen
    tex[:, :] = [0.72, 0.70, 0.66]

    baris_bata = 8
    kolom_bata = 4
    tinggi_sel = ukuran // baris_bata
    lebar_sel = ukuran // kolom_bata
    nat = 2

    rng = np.random.default_rng(7)
    for row in range(baris_bata):
        y0 = row * tinggi_sel + nat
        y1 = (row + 1) * tinggi_sel - nat
        if y1 <= y0:
            continue

        # Offset selang-seling tiap baris bata
        geser = (lebar_sel // 2) if (row % 2 == 1) else 0
        for col in range(-1, kolom_bata + 1):
            x0 = col * lebar_sel + geser + nat
            x1 = (col + 1) * lebar_sel + geser - nat

            cx0 = max(0, x0)
            cx1 = min(ukuran, x1)
            if cx1 <= cx0:
                continue

            var = rng.uniform(-0.08, 0.08)
            warna_bata = np.clip([0.74 + var, 0.27 + var * 0.5, 0.18 + var * 0.4], 0.0, 1.0)
            tex[y0:y1, cx0:cx1] = warna_bata

    return tex


def buat_tekstur_batu(ukuran=128):
    """Membuat gambar tekstur batu / blok batu berbintik abu-abu (RGB 0..1)."""
    rng = np.random.default_rng(21)
    kasar = rng.uniform(-0.14, 0.14, size=(ukuran // 2, ukuran // 2))
    img_kasar = Image.fromarray(np.clip((kasar + 0.5) * 255, 0, 255).astype(np.uint8)).resize(
        (ukuran, ukuran), resample=Image.Resampling.BILINEAR
    )
    pola = (np.array(img_kasar, dtype=float) / 255.0) - 0.5

    # Garis blok batu horizontal
    grid_batu = np.ones((ukuran, ukuran), dtype=float)
    for r in range(0, ukuran, ukuran // 4):
        grid_batu[max(0, r - 1):min(ukuran, r + 1), :] = 0.65

    dasar = 0.56 + 0.32 * pola
    rgb = np.clip(dasar[:, :, None] * grid_batu[:, :, None], 0.0, 1.0)
    return np.repeat(rgb, 3, axis=2)


def buat_tekstur_kain(ukuran=128):
    """Membuat gambar tekstur anyaman kain biru denim/tenun (RGB 0..1)."""
    y, x = np.mgrid[0:ukuran, 0:ukuran]
    anyaman_x = 0.5 + 0.5 * np.sin(2.0 * np.pi * x / 4.0)
    anyaman_y = 0.5 + 0.5 * np.sin(2.0 * np.pi * y / 4.0)
    tenun = 0.5 * (anyaman_x + anyaman_y)

    r = np.clip(0.18 + 0.16 * tenun, 0.0, 1.0)
    g = np.clip(0.34 + 0.22 * tenun, 0.0, 1.0)
    b = np.clip(0.62 + 0.28 * tenun, 0.0, 1.0)
    return np.dstack([r, g, b])


def sample_uv(tekstur, u, v):
    """Mengambil warna RGB dari tekstur berdasarkan koordinat UV (u, v in [0, 1])."""
    h, w, _ = tekstur.shape
    u_wrap = np.clip(u, 0.0, 1.0)
    v_wrap = np.clip(v, 0.0, 1.0)
    # v=1 berada di bagian atas gambar tekstur, v=0 di bagian bawah
    px = int(u_wrap * (w - 1))
    py = int((1.0 - v_wrap) * (h - 1))
    return tekstur[py, px]


def shading_sederhana(normal, warna_uv):
    """Menambahkan pencahayaan difus sederhana agar bentuk 3D terlihat jelas."""
    arah_cahaya = np.array([0.5, -0.6, 0.8], dtype=float)
    arah_cahaya /= np.linalg.norm(arah_cahaya)
    n = normal / (np.linalg.norm(normal) + 1e-9)
    ndotl = max(0.0, float(np.dot(n, arah_cahaya)))
    faktor = 0.45 + 0.55 * ndotl
    return np.clip(np.array(warna_uv) * faktor, 0.0, 1.0)


def tambah_objek_bertekstur(ax, quads_dan_uv, tekstur):
    """Menambahkan polygon beserta warna hasil sampling koordinat UV ke Axes 3D."""
    polys = []
    colors = []

    for vertices, uvs in quads_dan_uv:
        pts = np.array(vertices, dtype=float)
        uv_arr = np.array(uvs, dtype=float)

        # Titik tengah UV untuk face color pada Poly3DCollection
        u_tengah = float(np.mean(uv_arr[:, 0]))
        v_tengah = float(np.mean(uv_arr[:, 1]))
        warna_tex = sample_uv(tekstur, u_tengah, v_tengah)

        normal = np.cross(pts[1] - pts[0], pts[2] - pts[0])
        warna_akhir = shading_sederhana(normal, warna_tex)

        polys.append(pts.tolist())
        colors.append(warna_akhir)

    koleksi = Poly3DCollection(polys, facecolors=colors, edgecolors=(0.15, 0.15, 0.15, 0.25), linewidths=0.25)
    ax.add_collection3d(koleksi)


def bangun_kubus_uv(pusat, ukuran=1.4):
    """Membangun sisi kubus beserta koordinat UV [0..1] tiap sisi."""
    h = ukuran / 2.0
    cx, cy, cz = pusat
    v = np.array([
        [cx - h, cy - h, cz - h],  # 0
        [cx + h, cy - h, cz - h],  # 1
        [cx + h, cy + h, cz - h],  # 2
        [cx - h, cy + h, cz - h],  # 3
        [cx - h, cy - h, cz + h],  # 4
        [cx + h, cy - h, cz + h],  # 5
        [cx + h, cy + h, cz + h],  # 6
        [cx - h, cy + h, cz + h],  # 7
    ])
    uv_quad = [[0.0, 0.0], [1.0, 0.0], [1.0, 1.0], [0.0, 1.0]]
    wajah = [
        ([v[4], v[5], v[6], v[7]], uv_quad),  # Depan
        ([v[1], v[0], v[3], v[2]], uv_quad),  # Belakang
        ([v[5], v[1], v[2], v[6]], uv_quad),  # Kanan
        ([v[0], v[4], v[7], v[3]], uv_quad),  # Kiri
        ([v[7], v[6], v[2], v[3]], uv_quad),  # Atas
        ([v[0], v[1], v[5], v[4]], uv_quad),  # Bawah
    ]
    return wajah


def bangun_bola_uv(pusat, radius=0.85, n_u=18, n_v=12):
    """Membangun bola dengan pemetaan koordinat UV sferis (u = longitude, v = latitude)."""
    cx, cy, cz = pusat
    u_vals = np.linspace(0.0, 1.0, n_u + 1)
    v_vals = np.linspace(0.0, 1.0, n_v + 1)

    hasil = []
    for i in range(n_u):
        u1, u2 = u_vals[i], u_vals[i + 1]
        phi1, phi2 = 2.0 * np.pi * u1, 2.0 * np.pi * u2
        for j in range(n_v):
            v1, v2 = v_vals[j], v_vals[j + 1]
            theta1 = (v1 - 0.5) * np.pi
            theta2 = (v2 - 0.5) * np.pi

            def titik(phi, theta):
                return [
                    cx + radius * np.cos(theta) * np.cos(phi),
                    cy + radius * np.cos(theta) * np.sin(phi),
                    cz + radius * np.sin(theta),
                ]

            quad = [titik(phi1, theta1), titik(phi2, theta1), titik(phi2, theta2), titik(phi1, theta2)]
            uvs = [[u1, v1], [u2, v1], [u2, v2], [u1, v2]]
            hasil.append((quad, uvs))
    return hasil


def bangun_silinder_uv(pusat, radius=0.68, tinggi=1.6, n_seg=22, n_stack=4):
    """Membangun silinder tegak (sumbu Z) dengan koordinat UV silindris."""
    cx, cy, cz = pusat
    z_vals = np.linspace(cz - tinggi / 2.0, cz + tinggi / 2.0, n_stack + 1)
    v_vals = np.linspace(0.0, 1.0, n_stack + 1)
    u_vals = np.linspace(0.0, 1.0, n_seg + 1)

    hasil = []
    for i in range(n_seg):
        u1, u2 = u_vals[i], u_vals[i + 1]
        a1, a2 = 2.0 * np.pi * u1, 2.0 * np.pi * u2
        for j in range(n_stack):
            z1, z2 = z_vals[j], z_vals[j + 1]
            v1, v2 = v_vals[j], v_vals[j + 1]

            quad = [
                [cx + radius * np.cos(a1), cy + radius * np.sin(a1), z1],
                [cx + radius * np.cos(a2), cy + radius * np.sin(a2), z1],
                [cx + radius * np.cos(a2), cy + radius * np.sin(a2), z2],
                [cx + radius * np.cos(a1), cy + radius * np.sin(a1), z2],
            ]
            uvs = [[u1, v1], [u2, v1], [u2, v2], [u1, v2]]
            hasil.append((quad, uvs))
    return hasil


def bangun_kerucut_uv(pusat, radius=0.82, tinggi=1.7, n_seg=22, n_stack=5):
    """Membangun kerucut (sumbu Z) dengan koordinat UV melingkar mengelilingi selimut."""
    cx, cy, cz = pusat
    z_alas = cz - tinggi / 2.0
    z_puncak = cz + tinggi / 2.0

    t_vals = np.linspace(0.0, 1.0, n_stack + 1)  # 0 = alas, 1 = puncak
    u_vals = np.linspace(0.0, 1.0, n_seg + 1)

    hasil = []
    for i in range(n_seg):
        u1, u2 = u_vals[i], u_vals[i + 1]
        a1, a2 = 2.0 * np.pi * u1, 2.0 * np.pi * u2
        for j in range(n_stack):
            t1, t2 = t_vals[j], t_vals[j + 1]
            r1 = radius * (1.0 - t1)
            r2 = radius * (1.0 - t2)
            z1 = z_alas + tinggi * t1
            z2 = z_alas + tinggi * t2

            quad = [
                [cx + r1 * np.cos(a1), cy + r1 * np.sin(a1), z1],
                [cx + r1 * np.cos(a2), cy + r1 * np.sin(a2), z1],
                [cx + r2 * np.cos(a2), cy + r2 * np.sin(a2), z2],
                [cx + r2 * np.cos(a1), cy + r2 * np.sin(a1), z2],
            ]
            uvs = [[u1, t1], [u2, t1], [u2, t2], [u1, t2]]
            hasil.append((quad, uvs))
    return hasil


def main():
    tex_kayu = buat_tekstur_kayu(128)
    tex_bata = buat_tekstur_bata(128)
    tex_batu = buat_tekstur_batu(128)
    tex_kain = buat_tekstur_kain(128)

    fig = plt.figure(figsize=(12.5, 5.5))
    ax = fig.add_subplot(111, projection="3d")

    # 1. Kubus (Tekstur Kayu)
    tambah_objek_bertekstur(ax, bangun_kubus_uv((-4.8, 0.0, 0.0), ukuran=1.45), tex_kayu)

    # 2. Bola (Tekstur Bata)
    tambah_objek_bertekstur(ax, bangun_bola_uv((-1.6, 0.0, 0.0), radius=0.88), tex_bata)

    # 3. Silinder (Tekstur Batu)
    tambah_objek_bertekstur(ax, bangun_silinder_uv((1.6, 0.0, 0.0), radius=0.68, tinggi=1.65), tex_batu)

    # 4. Kerucut (Tekstur Kain)
    tambah_objek_bertekstur(ax, bangun_kerucut_uv((4.8, 0.0, 0.0), radius=0.85, tinggi=1.75), tex_kain)

    ax.set_xlim(-6.2, 6.2)
    ax.set_ylim(-2.2, 2.2)
    ax.set_zlim(-1.8, 1.8)
    ax.set_box_aspect((12.4, 4.4, 3.6))
    ax.set_xlabel("X")
    ax.set_ylabel("Y")
    ax.set_zlabel("Z")
    ax.set_title(
        "Praktikum 9: Texture Mapping (Kubus Kayu, Bola Bata, Silinder Batu, Kerucut Kain)",
        fontsize=11,
        fontweight="bold",
    )
    ax.view_init(elev=18, azim=-78)

    plt.tight_layout()
    plt.savefig("praktikum9_texture_mapping.png", dpi=200)
    plt.show()


if __name__ == "__main__":
    main()