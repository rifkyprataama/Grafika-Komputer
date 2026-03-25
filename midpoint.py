import matplotlib.pyplot as plt

def gambar_lingkaran_midpoint(xc, yc, r):
    # Menyimpan daftar koordinat X dan Y untuk divisualisasikan
    titik_x = []
    titik_y = []

    # Fungsi untuk menambahkan 8 titik simetris berdasarkan pusat (xc, yc)
    def tambah_piksel(xc, yc, x, y):
        titik_simetris = [
            (xc + x, yc + y), (xc - x, yc + y),
            (xc + x, yc - y), (xc - x, yc - y),
            (xc + y, yc + x), (xc - y, yc + x),
            (xc + y, yc - x), (xc - y, yc - x)
        ]
        for px, py in titik_simetris:
            titik_x.append(px)
            titik_y.append(py)

    # 1. Tentukan nilai awal x dan y
    x = 0
    y = r
    
    # 2. Hitung nilai parameter P awal
    p = 1 - r

    # Tambahkan titik awal ke daftar plot
    tambah_piksel(xc, yc, x, y)

    # 3. Lakukan perulangan selama x < y
    while x < y:
        x += 1
        
        # Kondisi saat Pk < 0
        if p < 0:
            p = p + 2 * x + 1
        # Kondisi saat Pk >= 0
        else:
            y -= 1
            p = p + 2 * x + 1 - 2 * y
            
        # 4. Tentukan titik simetris dan plot
        tambah_piksel(xc, yc, x, y)

    # --- Bagian Visualisasi (Opsional tapi disarankan agar terlihat hasilnya) ---
    plt.figure(figsize=(6, 6))
    # Menggunakan marker 's' (square/persegi) untuk mensimulasikan bentuk piksel
    plt.scatter(titik_x, titik_y, color='blue', marker='s', s=100) 
    
    plt.title(f'Algoritma Midpoint\nTitik Pusat: ({xc}, {yc}), Radius: {r}')
    plt.xlabel('Sumbu X')
    plt.ylabel('Sumbu Y')
    plt.grid(True)
    plt.axis('equal') # Memastikan skala X dan Y sama agar lingkaran tidak lonjong
    plt.show()

# ==========================================
# Bagian Input Dinamis
# ==========================================
print("--- Program Algoritma Midpoint Lingkaran ---")
pusat_x = int(input("Masukkan titik pusat X : "))
pusat_y = int(input("Masukkan titik pusat Y : "))
radius = int(input("Masukkan nilai Radius  : "))

# Memanggil fungsi dengan parameter dinamis
gambar_lingkaran_midpoint(pusat_x, pusat_y, radius)