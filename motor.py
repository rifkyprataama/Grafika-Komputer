import pygame
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLU import *

# ==========================================
# 0. FUNGSI MATERIAL & PENCAHAYAAN
# ==========================================
def setup_lighting():
    glEnable(GL_LIGHTING)
    glEnable(GL_LIGHT0)
    glEnable(GL_NORMALIZE) 
    glShadeModel(GL_SMOOTH)

    # Cahaya menyerupai matahari dari arah depan atas
    light_position = [10.0, 10.0, 10.0, 0.0] 
    light_ambient = [0.4, 0.4, 0.4, 1.0]  
    light_diffuse = [0.9, 0.9, 0.8, 1.0]  
    light_specular = [1.0, 1.0, 1.0, 1.0] 

    glLightfv(GL_LIGHT0, GL_POSITION, light_position)
    glLightfv(GL_LIGHT0, GL_AMBIENT, light_ambient)
    glLightfv(GL_LIGHT0, GL_DIFFUSE, light_diffuse)
    glLightfv(GL_LIGHT0, GL_SPECULAR, light_specular)

def set_material(r, g, b, specular=0.5, shininess=50.0):
    ambient_diffuse = [r, g, b, 1.0]
    specular_arr = [specular, specular, specular, 1.0]
    glMaterialfv(GL_FRONT_AND_BACK, GL_AMBIENT_AND_DIFFUSE, ambient_diffuse)
    glMaterialfv(GL_FRONT_AND_BACK, GL_SPECULAR, specular_arr)
    glMaterialf(GL_FRONT_AND_BACK, GL_SHININESS, shininess)

# ==========================================
# 1. FUNGSI UNTUK MENGGAMBAR PRIMITIF OBJEK
# ==========================================
def gambar_kotak_solid():
    vertices = (
        ( 1,-1,-1), ( 1, 1,-1), (-1, 1,-1), (-1,-1,-1), 
        ( 1,-1, 1), ( 1, 1, 1), (-1,-1, 1), (-1, 1, 1)  
    )
    faces = [
        (( 0,  0, -1), (0, 1, 2, 3)), 
        (( 0,  0,  1), (4, 6, 7, 5)), 
        ((-1,  0,  0), (3, 2, 7, 6)), 
        (( 1,  0,  0), (0, 4, 5, 1)), 
        (( 0,  1,  0), (1, 5, 7, 2)), 
        (( 0, -1,  0), (0, 3, 6, 4))  
    ]
    glBegin(GL_QUADS)
    for normal, face_verts in faces:
        glNormal3fv(normal) 
        for v in face_verts:
            glVertex3fv(vertices[v])
    glEnd()

def gambar_roda():
    quad = gluNewQuadric()
    gluQuadricNormals(quad, GLU_SMOOTH)
    
    glPushMatrix()
    glTranslatef(0.0, 0.0, -0.25) 
    
    # Ban (Karet Matte)
    set_material(0.15, 0.15, 0.15, specular=0.1, shininess=10.0) 
    gluCylinder(quad, 0.5, 0.5, 0.5, 32, 1) 
    
    # Pelek (Logam Krom)
    set_material(0.8, 0.8, 0.8, specular=1.0, shininess=100.0)
    gluDisk(quad, 0.0, 0.5, 32, 1) 
    glTranslatef(0.0, 0.0, 0.5)
    gluDisk(quad, 0.0, 0.5, 32, 1) 
    
    glPopMatrix()

# ==========================================
# 2. HIERARCHICAL MODELING (MOTOR & LINGKUNGAN)
# ==========================================
def gambar_jalan_dan_pemandangan():
    # A. JALAN RAYA (Aspal)
    glPushMatrix()
    set_material(0.2, 0.2, 0.2, specular=0.0, shininess=0.0) # Aspal kasar
    glTranslatef(0.0, -0.1, 0.0) 
    glScalef(100.0, 0.1, 3.0)    # Jalan dibuat membentang sangat panjang di sumbu X
    gambar_kotak_solid()
    glPopMatrix()

    # B. MARKA JALAN (Garis Putih)
    glPushMatrix()
    set_material(0.9, 0.9, 0.9, specular=0.1, shininess=10.0)
    glTranslatef(0.0, 0.01, 0.0) # Sedikit melayang agar tidak menumpuk dengan aspal
    for i in range(-50, 50, 4):  
        glPushMatrix()
        glTranslatef(i, 0.0, 0.0)
        glScalef(1.0, 0.05, 0.2)
        gambar_kotak_solid()
        glPopMatrix()
    glPopMatrix()

    # C. GUNUNG (Background)
    quad = gluNewQuadric()
    gluQuadricNormals(quad, GLU_SMOOTH)
    set_material(0.2, 0.5, 0.2, specular=0.0, shininess=0.0) # Hijau
    
    posisi_gunung = [
        (-15.0, -10.0, 8.0, 10.0),  # (x, z, radius_bawah, tinggi)
        (0.0, -12.0, 10.0, 15.0),
        (20.0, -8.0, 7.0, 9.0),
        (35.0, -15.0, 12.0, 14.0)
    ]
    for x, z, r, t in posisi_gunung:
        glPushMatrix()
        glTranslatef(x, 0.0, z)          
        glRotatef(-90, 1.0, 0.0, 0.0)    
        gluCylinder(quad, r, 0.0, t, 32, 1) # Kerucut (radius atas = 0)
        glPopMatrix()

def gambar_motor(gerak_x, gerak_z, sudut_stang, sudut_roda):
    glPushMatrix() 
    glTranslatef(gerak_x, 0.5, gerak_z) # Motor berada tepat di atas jalan
    
    # 1. BADAN MOTOR
    glPushMatrix()
    glTranslatef(0.0, 0.5, 0.0)
    glScalef(1.5, 0.4, 0.5)
    set_material(0.8, 0.1, 0.1, specular=0.8, shininess=90.0) # Bodi merah mengkilap
    gambar_kotak_solid()
    glPopMatrix() 
    
    # 2. RODA BELAKANG
    glPushMatrix()
    glTranslatef(-1.2, 0.0, 0.0) 
    glRotatef(sudut_roda, 0.0, 0.0, 1.0) # Roda berputar hierarkis
    gambar_roda()
    glPopMatrix() 
    
    # 3. KEMUDI & RODA DEPAN
    glPushMatrix()
    glTranslatef(1.2, 0.5, 0.0)           
    glRotatef(sudut_stang, 0.0, 1.0, 0.0) 
    
    # Garpu Stang
    glPushMatrix()
    glTranslatef(0.0, 0.0, 0.0)
    glScalef(0.2, 0.8, 0.2)
    set_material(0.9, 0.9, 0.95, specular=1.0, shininess=120.0) # Logam krom
    gambar_kotak_solid()
    glPopMatrix()
    
    # Roda Depan 
    glPushMatrix()
    glTranslatef(0.0, -0.5, 0.0)         
    glRotatef(sudut_roda, 0.0, 0.0, 1.0) 
    gambar_roda()
    glPopMatrix()
    
    glPopMatrix() 
    glPopMatrix() 

# ==========================================
# 3. MAIN LOOP
# ==========================================
def main():
    pygame.init()
    display = (800, 600)
    pygame.display.set_mode(display, DOUBLEBUF | OPENGL)
    pygame.display.set_caption("Motor 3D - Tampak Samping (Side-Scroller)")

    # ---------------------------------------------------------
    # FIX: PENGATURAN MATRIKS PROYEKSI (KAMERA / Lensa)
    # ---------------------------------------------------------
    glMatrixMode(GL_PROJECTION) # Fokus pada lensa kamera
    glLoadIdentity()
    gluPerspective(45, (display[0] / display[1]), 0.1, 100.0) 

    # ---------------------------------------------------------
    # FIX: KEMBALI KE MATRIKS MODELVIEW (Dunia / Objek)
    # ---------------------------------------------------------
    glMatrixMode(GL_MODELVIEW) 

    glEnable(GL_DEPTH_TEST) 
    setup_lighting()
    
    # Warna Langit (Biru Cerah)
    glClearColor(0.4, 0.7, 1.0, 1.0)

    gerak_x = 0.0
    gerak_z = 0.0
    sudut_roda = 0.0
    sudut_stang = 0.0
    clock = pygame.time.Clock()
    
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()

        keys = pygame.key.get_pressed()
        
        # Logika Gerak (Maju/Mundur)
        if keys[K_w]: 
            gerak_x += 0.1
            sudut_roda -= 10.0 
        if keys[K_s]: 
            gerak_x -= 0.1
            sudut_roda += 10.0 
        
        # Logika Stang (Belok) - opsional karena dari samping
        if keys[K_a]: 
            sudut_stang = min(sudut_stang + 2.0, 45.0) 
        if keys[K_d]: 
            sudut_stang = max(sudut_stang - 2.0, -45.0)
        
        # Mengembalikan stang ke tengah jika A/D dilepas
        if not keys[K_a] and not keys[K_d]:
            if sudut_stang > 0: sudut_stang -= 1.0
            if sudut_stang < 0: sudut_stang += 1.0

        # Bersihkan layar setiap frame
        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
        glLoadIdentity() # Reset posisi dunia 
        
        # --- KAMERA MENGIKUTI MOTOR (Tampak Samping) ---
        # Posisi Mata X mengikuti gerak_x motor agar kamera seolah-olah "menempel"
        gluLookAt(gerak_x, 2.0, 12.0,  # Posisi Mata (X, Y, Z)
                  gerak_x, 1.0, 0.0,   # Titik Fokus / Target (X, Y, Z)
                  0.0, 1.0, 0.0)       # Arah "Atas" (Up Vector)
        
        # Gambar lingkungan statis
        gambar_jalan_dan_pemandangan()
        
        # Gambar motor yang merespons keyboard
        gambar_motor(gerak_x, gerak_z, sudut_stang, sudut_roda)
        
        pygame.display.flip()
        clock.tick(60)

if __name__ == "__main__":
    main()