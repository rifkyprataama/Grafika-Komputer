import matplotlib.pyplot as plt

def scanline_polygon_fill_animated(vertices):
    # Mengambil koordinat x dan y dari vertex
    x = [v[0] for v in vertices]
    y = [v[1] for v in vertices]
    
    # Mencari batas minimum dan maksimum y untuk proses scanline
    ymin = int(min(y))
    ymax = int(max(y))
    
    # Menyalakan mode interaktif matplotlib untuk animasi
    plt.ion()
    fig, ax = plt.subplots(figsize=(10, 6))
    
    # Menggambar garis tepi poligon terlebih dahulu
    ax.plot(x + [x[0]], y + [y[0]], color='blue', linewidth=3)
    ax.set_title("Animasi Scan Line Polygon Fill")
    ax.grid(True)
    ax.set_xlim(0, 90)
    ax.set_ylim(-5, 45)
    
    # Proses Scanline dari bawah ke atas
    for scan_y in range(ymin, ymax + 1):
        intersections = []
        
        # Step 1: Temukan titik perpotongan antara scan line dengan sisi poligon [cite: 79]
        for i in range(len(vertices)):
            x1, y1 = vertices[i]
            x2, y2 = vertices[(i + 1) % len(vertices)]
            
            if min(y1, y2) <= scan_y < max(y1, y2):
                x_int = x1 + (scan_y - y1) * (x2 - x1) / (y2 - y1)
                intersections.append(x_int)
        
        # Step 2: Urutkan titik perpotongan dari kiri ke kanan [cite: 80]
        intersections.sort()
        
        # Step 3: Lakukan pemasangan dan isi warna di antara pasangan titik [cite: 81]
        for i in range(0, len(intersections), 2):
            if i + 1 < len(intersections):
                ax.plot([intersections[i], intersections[i+1]], [scan_y, scan_y], color='yellow', linewidth=1.5)
        
        # Memperbarui kanvas gambar dan memberikan jeda 0.05 detik per garis
        plt.draw()
        plt.pause(0.05)

    # Mematikan mode interaktif agar window tidak langsung tertutup setelah selesai
    plt.ioff()
    plt.show()

# Titik-titik sudut poligon berdasarkan ilustrasi contoh
polygon_vertices = [(10, 0), (10, 30), (20, 40), (30, 30), (40, 40), (50, 30), (50, 20), (80, 25), (80, 0)]

# Menjalankan fungsi animasi
scanline_polygon_fill_animated(polygon_vertices)