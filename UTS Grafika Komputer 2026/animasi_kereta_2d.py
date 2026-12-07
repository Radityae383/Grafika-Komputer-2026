import tkinter as tk
import math
import time
import os


def lerp(a, b, t):
    return a + (b - a) * t


def lerp_hex(c1, c2, t):
    t = max(0.0, min(1.0, t))
    r1, g1, b1 = int(c1[1:3], 16), int(c1[3:5], 16), int(c1[5:7], 16)
    r2, g2, b2 = int(c2[1:3], 16), int(c2[3:5], 16), int(c2[5:7], 16)
    r = int(round(lerp(r1, r2, t)))
    g = int(round(lerp(g1, g2, t)))
    b = int(round(lerp(b1, b2, t)))
    return f"#{r:02x}{g:02x}{b:02x}"


def rotasi_titik(x, y, cx, cy, sudut_rad):
    dx = x - cx
    dy = y - cy
    return (
        cx + dx * math.cos(sudut_rad) - dy * math.sin(sudut_rad),
        cy + dx * math.sin(sudut_rad) + dy * math.cos(sudut_rad),
    )


def gambar_garis_bresenham(canvas, x0, y0, x1, y1, color="#FFFFFF", step=2, size=2, tags="alg"):
    x0, y0, x1, y1 = int(round(x0)), int(round(y0)), int(round(x1)), int(round(y1))
    dx = abs(x1 - x0)
    dy = abs(y1 - y0)
    sx = 1 if x0 < x1 else -1
    sy = 1 if y0 < y1 else -1
    err = dx - dy
    n = 0

    while True:
        if n % step == 0:
            canvas.create_oval(x0, y0, x0 + size, y0 + size, fill=color, outline="", tags=tags)
        if x0 == x1 and y0 == y1:
            break
        e2 = 2 * err
        if e2 > -dy:
            err -= dy
            x0 += sx
        if e2 < dx:
            err += dx
            y0 += sy
        n += 1


def gambar_lingkaran_midpoint(canvas, cx, cy, r, color="#FFFFFF", step=2, size=2, tags="alg"):
    cx, cy, r = int(round(cx)), int(round(cy)), int(round(r))
    if r <= 0:
        return
    x = 0
    y = r
    p = 1 - r
    n = 0

    def plot8(xc, yc, xv, yv):
        pts = [
            (xc + xv, yc + yv), (xc - xv, yc + yv),
            (xc + xv, yc - yv), (xc - xv, yc - yv),
            (xc + yv, yc + xv), (xc - yv, yc + xv),
            (xc + yv, yc - xv), (xc - yv, yc - xv),
        ]
        for px, py in pts:
            canvas.create_oval(px, py, px + size, py + size, fill=color, outline="", tags=tags)

    plot8(cx, cy, x, y)
    while x < y:
        x += 1
        if p < 0:
            p += 2 * x + 1
        else:
            y -= 1
            p += 2 * (x - y) + 1
        if n % step == 0:
            plot8(cx, cy, x, y)
        n += 1


class AplikasiKeretaHalus2D:
    def __init__(self, root):
        self.root = root
        self.root.title("Kereta Pegunungan 2D (Smooth Style) - Grafika Komputer")

        self.width = 840
        self.height = 480
        self.fps_target = 30
        self.fps_nyata = 30.0
        self.berjalan = True

        self.t_sim = 0.0
        self.last_frame_time = time.perf_counter()

        # Muat aset kereta jika ada di folder aktif / folder skrip
        base_dir = os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else os.getcwd()
        self.asset_path = os.path.join(base_dir, "kereta_aset.png")
        self.aset_kereta = None
        if os.path.exists(self.asset_path):
            try:
                raw_img = tk.PhotoImage(file=self.asset_path)
                if raw_img.width() > 360:
                    faktor = max(1, raw_img.width() // 320)
                    raw_img = raw_img.subsample(faktor, faktor)
                self.aset_kereta = raw_img
            except tk.TclError:
                self.aset_kereta = None

        # Parameter objek & transformasi
        self.kereta_x = -260.0      # Translasi utama sumbu X
        self.rel_y = 355.0
        self.sudut_roda = 0.0       # Rotasi roda (fallback) & sinar matahari
        self.sudut_kincir = 0.0     # Rotasi baling-baling kincir angin di bukit
        self.skala_matahari = 1.0   # Scaling matahari
        self.asap_list = []

        self.awan_list = [
            {"x": 130.0, "y": 82.0, "vx": 14.0, "scale": 1.0},
            {"x": 410.0, "y": 115.0, "vx": 9.5, "scale": 0.8},
            {"x": 660.0, "y": 68.0, "vx": 17.0, "scale": 1.1},
        ]

        bar = tk.Frame(root, bg="#1E242B", padx=8, pady=5)
        bar.pack(fill=tk.X)

        tk.Label(bar, text="FPS Target:", fg="#EEE", bg="#1E242B").pack(side=tk.LEFT)
        self.slider_fps = tk.Scale(
            bar, from_=10, to=60, orient=tk.HORIZONTAL,
            bg="#1E242B", fg="#EEE", highlightthickness=0, command=self.ubah_fps
        )
        self.slider_fps.set(self.fps_target)
        self.slider_fps.pack(side=tk.LEFT, padx=6)

        self.btn_pause = tk.Button(bar, text="Pause", command=self.toggle_pause)
        self.btn_pause.pack(side=tk.LEFT, padx=4)

        self.btn_reset = tk.Button(bar, text="Reset", command=self.reset_state)
        self.btn_reset.pack(side=tk.LEFT, padx=4)

        status_aset = "Aset: kereta_aset.png" if self.aset_kereta else "Aset: Smooth Vector + Algoritma"
        tk.Label(bar, text=status_aset, fg="#82E0AA", bg="#1E242B", font=("Segoe UI", 9)).pack(side=tk.RIGHT)

        self.canvas = tk.Canvas(root, width=self.width, height=self.height, highlightthickness=0)
        self.canvas.pack()

        self.loop()

    def ubah_fps(self, val):
        self.fps_target = max(1, int(val))

    def toggle_pause(self):
        self.berjalan = not self.berjalan
        self.btn_pause.config(text="Play" if not self.berjalan else "Pause")

    def reset_state(self):
        self.t_sim = 0.0
        self.kereta_x = -260.0
        self.sudut_roda = 0.0
        self.sudut_kincir = 0.0
        self.skala_matahari = 1.0
        self.asap_list.clear()

    def posisi_cerobong(self):
        if self.aset_kereta:
            # Disesuaikan untuk posisi cerobong lokomotif pada kereta_aset.png
            w_aset = self.aset_kereta.width()
            h_aset = self.aset_kereta.height()
            y_aset = self.rel_y - h_aset + 8
            cx = self.kereta_x + w_aset * 0.73
            cy = y_aset + h_aset * 0.14
            return cx, cy
        # Posisi cerobong pada kereta vector bawaan
        return self.kereta_x + 236.0, self.rel_y - 104.0

    def gambar_langit_halus(self, horizon_y):
        pita = 24
        tinggi_pita = horizon_y / pita
        for i in range(pita):
            t = i / float(pita - 1)
            if t < 0.5:
                col = lerp_hex("#2C3E50", "#E67E22", t / 0.5)
            else:
                col = lerp_hex("#E67E22", "#F9E79F", (t - 0.5) / 0.5)
            y0 = int(round(i * tinggi_pita))
            y1 = int(round((i + 1) * tinggi_pita)) + 1
            self.canvas.create_rectangle(0, y0, self.width, y1, fill=col, outline="")

    def gambar_awan_halus(self, awan):
        x, y, s = awan["x"], awan["y"], awan["scale"]
        self.canvas.create_oval(x - 42 * s, y - 10 * s, x + 42 * s, y + 22 * s, fill="#D5A68C", outline="")
        for dx, dy, r in [(-28 * s, 2 * s, 20 * s), (-6 * s, -8 * s, 26 * s), (18 * s, -4 * s, 22 * s), (34 * s, 4 * s, 16 * s)]:
            self.canvas.create_oval(x + dx - r, y + dy - r, x + dx + r, y + dy + r, fill="#FFF9F2", outline="")

    def gambar_kincir_angin(self, kx, ky):
        # Menara kincir di bukit
        self.canvas.create_polygon(
            kx - 9, ky,
            kx + 9, ky,
            kx + 5, ky - 46,
            kx - 5, ky - 46,
            fill="#F8F9F9", outline="#34495E", width=1
        )
        self.canvas.create_polygon(
            kx - 7, ky - 46,
            kx + 7, ky - 46,
            kx, ky - 56,
            fill="#C0392B", outline="#78281F", width=1
        )

        # Poros & 4 baling-baling berotasi
        hub_x, hub_y = kx, ky - 44
        panjang_baling = 28
        for k in range(4):
            sudut = self.sudut_kincir + k * (math.pi / 2.0)
            ujung_x, ujung_y = rotasi_titik(hub_x + panjang_baling, hub_y, hub_x, hub_y, sudut)
            sisi1_x, sisi1_y = rotasi_titik(hub_x + panjang_baling * 0.72, hub_y - 4, hub_x, hub_y, sudut)
            sisi2_x, sisi2_y = rotasi_titik(hub_x + panjang_baling * 0.72, hub_y + 4, hub_x, hub_y, sudut)

            gambar_garis_bresenham(self.canvas, hub_x, hub_y, ujung_x, ujung_y, color="#2C3E50", step=1, size=2)
            self.canvas.create_polygon(
                hub_x, hub_y,
                sisi1_x, sisi1_y,
                ujung_x, ujung_y,
                sisi2_x, sisi2_y,
                fill="#ECF0F1", outline="#2C3E50", width=1
            )

        self.canvas.create_oval(hub_x - 4, hub_y - 4, hub_x + 4, hub_y + 4, fill="#E67E22", outline="#2C3E50", width=1)
        gambar_lingkaran_midpoint(self.canvas, hub_x, hub_y, 7, color="#F39C12", step=2, size=2)

    def gambar_roda_halus(self, rx, ry, r):
        self.canvas.create_oval(rx - r, ry - r, rx + r, ry + r, fill="#212529", outline="#DEE2E6", width=2)
        gambar_lingkaran_midpoint(self.canvas, rx, ry, r - 3, color="#ADB5BD", step=2, size=2)
        for k in range(4):
            ang = self.sudut_roda + k * (math.pi / 2.0)
            x1, y1 = rotasi_titik(rx - r + 5, ry, rx, ry, ang)
            x2, y2 = rotasi_titik(rx + r - 5, ry, rx, ry, ang)
            gambar_garis_bresenham(self.canvas, x1, y1, x2, y2, color="#F8F9FA", step=2, size=2)

    def gambar_kereta_halus(self, kx, ground_y):
        g_x = kx
        g_y = ground_y - 66
        self.canvas.create_rectangle(g_x, g_y, g_x + 114, g_y + 50, fill="#1E8449", outline="#145A32", width=2)
        self.canvas.create_rectangle(g_x - 4, g_y - 7, g_x + 118, g_y, fill="#F8F9F9", outline="#BDC3C7", width=1)
        for j in range(5):
            wx = g_x + 12 + j * 20
            self.canvas.create_rectangle(wx, g_y + 10, wx + 13, g_y + 26, fill="#FCF3CF", outline="#145A32", width=1)
        self.gambar_roda_halus(g_x + 28, ground_y - 10, 12)
        self.gambar_roda_halus(g_x + 86, ground_y - 10, 12)

        gambar_garis_bresenham(self.canvas, g_x + 114, g_y + 34, g_x + 134, g_y + 34, color="#212529", step=1, size=3)

        l_x = kx + 134
        l_y = ground_y - 78
        self.canvas.create_rectangle(l_x, l_y, l_x + 132, l_y + 62, fill="#1C2127", outline="#111418", width=2)
        self.canvas.create_rectangle(l_x + 6, l_y - 22, l_x + 45, l_y, fill="#272E37", outline="#111418", width=2)
        self.canvas.create_rectangle(l_x + 14, l_y - 16, l_x + 37, l_y - 5, fill="#FCF3CF", outline="#111418", width=1)
        self.canvas.create_rectangle(l_x + 92, l_y - 24, l_x + 112, l_y, fill="#922B21", outline="#111418", width=2)
        self.canvas.create_rectangle(l_x + 126, l_y + 38, l_x + 140, l_y + 58, fill="#C0392B", outline="#78281F", width=1)

        self.gambar_roda_halus(l_x + 32, ground_y - 10, 12)
        self.gambar_roda_halus(l_x + 68, ground_y - 10, 12)
        self.gambar_roda_halus(l_x + 102, ground_y - 10, 12)

    def render_scene(self):
        self.canvas.delete("all")
        horizon_y = 275

        # [LAYER 1: Langit halus]
        self.gambar_langit_halus(horizon_y)

        # [LAYER 2: Matahari halus + scaling + sinar Bresenham & lingkaran Midpoint]
        sun_x, sun_y = 205, 155
        r_sun = 40 * self.skala_matahari
        self.canvas.create_oval(
            sun_x - r_sun - 14, sun_y - r_sun - 14,
            sun_x + r_sun + 14, sun_y + r_sun + 14,
            fill="#F5B041", outline=""
        )
        self.canvas.create_oval(
            sun_x - r_sun, sun_y - r_sun,
            sun_x + r_sun, sun_y + r_sun,
            fill="#FEF9E7", outline="#F39C12", width=2
        )
        gambar_lingkaran_midpoint(self.canvas, sun_x, sun_y, r_sun + 6, color="#FDEBD0", step=2, size=2)

        for i in range(12):
            ang = i * (math.pi / 6.0) + self.t_sim * 0.35
            x1 = sun_x + math.cos(ang) * (r_sun + 9)
            y1 = sun_y + math.sin(ang) * (r_sun + 9)
            x2 = sun_x + math.cos(ang) * (r_sun + 24)
            y2 = sun_y + math.sin(ang) * (r_sun + 24)
            gambar_garis_bresenham(self.canvas, x1, y1, x2, y2, color="#FFF3CD", step=2, size=2)

        # [LAYER 3: Awan halus]
        for awan in self.awan_list:
            self.gambar_awan_halus(awan)

        # [LAYER 4: Pegunungan & perbukitan halus + kincir angin berotasi]
        self.canvas.create_polygon(0, horizon_y, 130, 165, 310, horizon_y, fill="#5D6D7E", outline="")
        self.canvas.create_polygon(250, horizon_y, 465, 135, 705, horizon_y, fill="#4A607A", outline="")
        self.canvas.create_polygon(555, horizon_y, 725, 175, self.width, horizon_y, fill="#34495E", outline="")

        self.canvas.create_rectangle(0, horizon_y, self.width, self.height, fill="#2E7D32", outline="")
        self.canvas.create_polygon(0, self.height, 240, horizon_y + 12, 570, self.height, fill="#388E3C", outline="")
        self.canvas.create_polygon(390, self.height, 705, horizon_y + 18, self.width, self.height, fill="#1B5E20", outline="")

        self.gambar_kincir_angin(615, horizon_y + 14)

        # [LAYER 5: Asap halus (scaling membesar)]
        for asap in self.asap_list:
            ra = asap["r"]
            self.canvas.create_oval(asap["x"] - ra, asap["y"] - ra, asap["x"] + ra, asap["y"] + ra, fill="#F4F6F7", outline="#D5DBDB")

        # [LAYER 6: Rel & tanah]
        rail_y = int(self.rel_y)
        self.canvas.create_rectangle(0, rail_y + 6, self.width, self.height, fill="#4E342E", outline="")
        bantalan_offset = int((self.kereta_x * 0.35) % 28)
        for bx in range(-28 - bantalan_offset, self.width + 28, 28):
            self.canvas.create_rectangle(bx, rail_y, bx + 12, rail_y + 8, fill="#3E2723", outline="")
        self.canvas.create_line(0, rail_y - 2, self.width, rail_y - 2, fill="#E5E8E8", width=3)

        # [LAYER 7: Kereta (aset PNG jika ada, atau smooth vector)]
        if self.aset_kereta:
            y_aset = rail_y - self.aset_kereta.height() + 8
            self.canvas.create_image(int(self.kereta_x), y_aset, anchor=tk.NW, image=self.aset_kereta)
        else:
            self.gambar_kereta_halus(self.kereta_x, rail_y - 2)

        # [LAYER 8: HUD pojok kiri atas]
        hud_text = f"FPS target: {self.fps_target} | nyata: {self.fps_nyata:.0f} | t = {self.t_sim:.1f} s"
        self.canvas.create_rectangle(8, 8, 265, 30, fill="#111418", outline="#343A40")
        self.canvas.create_text(14, 19, anchor=tk.W, text=hud_text, fill="#FFFFFF", font=("Consolas", 9, "bold"))

    def update_state(self, dt):
        self.t_sim += dt

        # 1. Translasi utama kereta
        kecepatan_x = 125.0
        self.kereta_x += kecepatan_x * dt
        lebar_objek = self.aset_kereta.width() if self.aset_kereta else 275
        if self.kereta_x > self.width + 40:
            self.kereta_x = -lebar_objek - 30

        # 2. Rotasi roda (fallback) & baling-baling kincir angin
        self.sudut_roda += (kecepatan_x * dt) / 12.0
        self.sudut_kincir += 1.6 * dt

        # 3. Scaling matahari & asap
        self.skala_matahari = 1.0 + math.sin(self.t_sim * 2.0) * 0.08

        cerobong_x, cerobong_y = self.posisi_cerobong()
        if int(self.t_sim * 12) != int((self.t_sim - dt) * 12) and -30 < cerobong_x < self.width:
            self.asap_list.append({"x": cerobong_x, "y": cerobong_y, "r": 6.0, "life": 1.3})

        for a in self.asap_list:
            a["x"] -= 22.0 * dt
            a["y"] -= 38.0 * dt
            a["r"] += 9.5 * dt
            a["life"] -= dt
        self.asap_list = [a for a in self.asap_list if a["life"] > 0]

        # 4. Translasi awan
        for awan in self.awan_list:
            awan["x"] += awan["vx"] * dt
            if awan["x"] - 70 > self.width:
                awan["x"] = -70

    def loop(self):
        now = time.perf_counter()
        dt = min(0.1, max(0.001, now - self.last_frame_time))
        self.last_frame_time = now

        if self.berjalan:
            self.update_state(dt)
            instant_fps = 1.0 / dt
            self.fps_nyata = self.fps_nyata * 0.85 + instant_fps * 0.15

        self.render_scene()

        interval_ms = max(1, int(1000 / self.fps_target))
        self.root.after(interval_ms, self.loop)


if __name__ == "__main__":
    root = tk.Tk()
    app = AplikasiKeretaHalus2D(root)
    root.mainloop()