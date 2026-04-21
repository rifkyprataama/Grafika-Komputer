import matplotlib.pyplot as plt

# Definisi konstanta Region Code (Bitwise)
INSIDE = 0  # 0000
LEFT   = 1  # 0001
RIGHT  = 2  # 0010
BOTTOM = 4  # 0100
TOP    = 8  # 1000

# Batas Window sesuai soal slide 28
X_MIN, X_MAX = 2, 8
Y_MIN, Y_MAX = 2, 8

def compute_outcode(x, y):
    """Menghitung region code untuk sebuah titik (x,y)"""
    code = INSIDE
    if x < X_MIN:      # Titik di kiri window
        code |= LEFT
    elif x > X_MAX:    # Titik di kanan window
        code |= RIGHT
    if y < Y_MIN:      # Titik di bawah window
        code |= BOTTOM
    elif y > Y_MAX:    # Titik di atas window
        code |= TOP
    return code

def cohen_sutherland(x1, y1, x2, y2):
    """Fungsi utama kliping garis dengan Cohen-Sutherland"""
    outcode1 = compute_outcode(x1, y1)
    outcode2 = compute_outcode(x2, y2)
    accept = False

    while True:
        # Kondisi 1: Kedua ujung di dalam window (Trivially Accepted)
        if outcode1 == 0 and outcode2 == 0:
            accept = True
            break
        # Kondisi 2: Kedua ujung di luar window pada sisi yang sama (Trivially Rejected)
        elif (outcode1 & outcode2) != 0:
            break
        # Kondisi 3: Sebagian garis ada di dalam window (Hitung Titik Potong)
        else:
            # Pilih titik yang berada di luar window
            outcode_out = outcode1 if outcode1 != 0 else outcode2
            x, y = 0.0, 0.0

            # Hitung titik potong dengan rumus persamaan garis
            if outcode_out & TOP:
                x = x1 + (x2 - x1) * (Y_MAX - y1) / (y2 - y1)
                y = Y_MAX
            elif outcode_out & BOTTOM:
                x = x1 + (x2 - x1) * (Y_MIN - y1) / (y2 - y1)
                y = Y_MIN
            elif outcode_out & RIGHT:
                y = y1 + (y2 - y1) * (X_MAX - x1) / (x2 - x1)
                x = X_MAX
            elif outcode_out & LEFT:
                y = y1 + (y2 - y1) * (X_MIN - x1) / (x2 - x1)
                x = X_MIN

            # Update titik yang di luar menjadi titik potong baru
            if outcode_out == outcode1:
                x1, y1 = x, y
                outcode1 = compute_outcode(x1, y1)
            else:
                x2, y2 = x, y
                outcode2 = compute_outcode(x2, y2)

    if accept:
        return (x1, y1, x2, y2)
    else:
        return None

# ================= KONDISI AWAL (DATA SOAL) =================
# Format: [x1, y1, x2, y2, Nama_Garis, Warna]
garis_data = [
    [4, 4, 6, 7, "Garis A (Accepted)", "blue"],
    [0, 1, 10, 1, "Garis B (Rejected)", "red"],
    [1, 5, 9, 4, "Garis C (Clipped)", "green"],
    [9, 9, 11, 5, "Garis D (Rejected)", "purple"],
    [1, 9, 5, 1, "Garis E (Clipped)", "orange"]
]

# ================= VISUALISASI MATPLOTLIB =================
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 6))

def draw_window(ax, title):
    ax.set_title(title)
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 10)
    ax.grid(True)
    # Gambar kotak window
    rect = plt.Rectangle((X_MIN, Y_MIN), X_MAX-X_MIN, Y_MAX-Y_MIN, 
                         fill=False, edgecolor='black', linestyle='--', linewidth=2)
    ax.add_patch(rect)

# Plot 1: Garis Sebelum Dikliping
draw_window(ax1, "Sebelum Kliping (Koordinat Asli)")
for g in garis_data:
    ax1.plot([g[0], g[2]], [g[1], g[3]], marker='o', color=g[5], label=g[4])
ax1.legend(loc='upper right', fontsize=8)

# Plot 2: Garis Sesudah Dikliping
draw_window(ax2, "Sesudah Kliping Cohen-Sutherland")
for g in garis_data:
    hasil = cohen_sutherland(g[0], g[1], g[2], g[3])
    if hasil: # Jika garis di-accept atau di-clip
        ax2.plot([hasil[0], hasil[2]], [hasil[1], hasil[3]], marker='o', color=g[5], label=g[4])

plt.tight_layout()
plt.show()