import mysql.connector
from mysql.connector import Error

# --- Conexión a la base de datos ---
def create_connection():
    try:
        conn = mysql.connector.connect(
            host='localhost',
            user='root',
            password='',  # Cambia esto por tu contraseña
            database='marketplace'
        )
        return conn
    except Error as e:
        print(f"Error de conexión: {e}")
        return None

# ======================
# === TABLA USUARIO ===
# ======================
def get_users():
    conn = create_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT id_usuario, nombre, correo FROM usuario")
    rows = cursor.fetchall()
    cursor.close()
    conn.close()
    return rows

def insert_user(nombre, correo, password):
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO usuario (nombre, correo, password) VALUES (%s, %s, %s)",
        (nombre, correo, password)
    )
    conn.commit()
    cursor.close()
    conn.close()

# ======================
# === TABLA CATEGORIA ===
# ======================
def get_categorias():
    conn = create_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT id_categoria, nombre_categoria, descripcion FROM categoria")
    rows = cursor.fetchall()
    cursor.close()
    conn.close()
    return rows

def insert_categoria(nombre_categoria, descripcion):
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO categoria (nombre_categoria, descripcion) VALUES (%s, %s)",
        (nombre_categoria, descripcion)
    )
    conn.commit()
    cursor.close()
    conn.close()

# ======================
# === TABLA ARTICULO ===
# ======================
def get_articulos():
    conn = create_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("""
        SELECT id_articulo, nombre, descripcion, precio_inicial, id_usuario, id_categoria, estado, fecha_publicacion, fecha_limite
        FROM articulo
    """)
    rows = cursor.fetchall()
    cursor.close()
    conn.close()
    return rows

def insert_articulo(nombre, descripcion, precio_inicial, id_usuario, id_categoria, estado='publicado', fecha_limite=None):
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO articulo (nombre, descripcion, precio_inicial, id_usuario, id_categoria, estado, fecha_limite)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
    """, (nombre, descripcion, precio_inicial, id_usuario, id_categoria, estado, fecha_limite))
    conn.commit()
    cursor.close()
    conn.close()

# ======================
# === TABLA OFERTA ===
# ======================
def get_ofertas():
    conn = create_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("""
        SELECT id_oferta, id_articulo, id_usuario, monto, fecha_oferta, estado_oferta
        FROM oferta
    """)
    rows = cursor.fetchall()
    cursor.close()
    conn.close()
    return rows

def insert_oferta(id_articulo, id_usuario, monto, estado_oferta='activa'):
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO oferta (id_articulo, id_usuario, monto, estado_oferta)
        VALUES (%s, %s, %s, %s)
    """, (id_articulo, id_usuario, monto, estado_oferta))
    conn.commit()
    cursor.close()
    conn.close()

# ======================
# === TABLA COMENTARIO ===
# ======================
def get_comentarios():
    conn = create_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("""
        SELECT id_comentario, emisor, receptor, contenido, calificacion, fecha_comentario
        FROM comentario
    """)
    rows = cursor.fetchall()
    cursor.close()
    conn.close()
    return rows

def insert_comentario(emisor, receptor, contenido, calificacion):
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO comentario (emisor, receptor, contenido, calificacion)
        VALUES (%s, %s, %s, %s)
    """, (emisor, receptor, contenido, calificacion))
    conn.commit()
    cursor.close()
    conn.close()

# ======================
# === TABLA HISTORIAL ===
# ======================
def get_historial():
    conn = create_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("""
        SELECT id_historial, id_articulo, id_comprador, id_vendedor, precio_final, fecha_venta
        FROM historial
    """)
    rows = cursor.fetchall()
    cursor.close()
    conn.close()
    return rows

def insert_historial(id_articulo, id_comprador, id_vendedor, precio_final):
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO historial (id_articulo, id_comprador, id_vendedor, precio_final)
        VALUES (%s, %s, %s, %s)
    """, (id_articulo, id_comprador, id_vendedor, precio_final))
    conn.commit()
    cursor.close()
    conn.close()
