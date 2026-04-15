from flask import Flask, request, jsonify, send_from_directory
from werkzeug.security import generate_password_hash, check_password_hash
import sqlite3
import os

# Configurar Flask para que sirva los archivos de la carpeta 'public'
app = Flask(__name__, static_folder='public', static_url_path='')

DB_FILE = 'database.sqlite'

# Función para conectar a la Base de Datos SQLite
def get_db():
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row # Permite acceder a las columnas por nombre
    return conn

# Inicializar Base de Datos (Crear tablas si no existen)
def init_db():
    with get_db() as conn:
        cursor = conn.cursor()
        # Tabla de Usuarios
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                password TEXT NOT NULL
            )
        ''')
        # Tabla de Productos
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS products (
                id TEXT PRIMARY KEY,
                name TEXT NOT NULL,
                brand TEXT,
                price REAL,
                stock INTEGER
            )
        ''')
        conn.commit()

# ==========================================
# RUTAS DE LA API (Endpoints)
# ==========================================

# Ruta principal: Sirve el archivo index.html de la carpeta public
@app.route('/')
def index():
    return app.send_static_file('index.html')

# 1. Registro de Usuario
@app.route('/api/register', methods=['POST'])
def register():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')

    if not username or not password:
        return jsonify({'error': 'Usuario y contraseña son requeridos'}), 400

    # Encriptar la contraseña (hash)
    hashed_password = generate_password_hash(password)

    try:
        with get_db() as conn:
            cursor = conn.cursor()
            cursor.execute('INSERT INTO users (username, password) VALUES (?, ?)', (username, hashed_password))
            conn.commit()
        return jsonify({'message': 'Usuario registrado exitosamente.'}), 201
    except sqlite3.IntegrityError:
        # Error si el usuario ya existe (restricción UNIQUE)
        return jsonify({'error': 'El usuario ya existe.'}), 409
    except Exception as e:
        return jsonify({'error': 'Error interno del servidor.'}), 500

# 2. Inicio de Sesión
@app.route('/api/login', methods=['POST'])
def login():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')

    with get_db() as conn:
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM users WHERE username = ?', (username,))
        user = cursor.fetchone()

    # Verificar si el usuario existe y si la contraseña coincide con el Hash
    if user and check_password_hash(user['password'], password):
        return jsonify({'message': 'Login exitoso', 'username': user['username']}), 200
    else:
        return jsonify({'error': 'Credenciales inválidas.'}), 401

# 3. Obtener todos los productos
@app.route('/api/products', methods=['GET'])
def get_products():
    with get_db() as conn:
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM products')
        rows = cursor.fetchall()
        # Convertir las filas a un diccionario (JSON)
        products = [dict(row) for row in rows]
    return jsonify(products), 200

# 4. Agregar un producto
@app.route('/api/products', methods=['POST'])
def add_product():
    data = request.get_json()
    try:
        with get_db() as conn:
            cursor = conn.cursor()
            cursor.execute(
                'INSERT INTO products (id, name, brand, price, stock) VALUES (?, ?, ?, ?, ?)',
                (data['id'], data['name'], data['brand'], data['price'], data['stock'])
            )
            conn.commit()
        return jsonify({'message': 'Producto guardado.', 'product': data}), 201
    except Exception as e:
        return jsonify({'error': 'Error al guardar el producto.'}), 500

# 5. Eliminar un producto
@app.route('/api/products/<product_id>', methods=['DELETE'])
def delete_product(product_id):
    try:
        with get_db() as conn:
            cursor = conn.cursor()
            cursor.execute('DELETE FROM products WHERE id = ?', (product_id,))
            conn.commit()
        return jsonify({'message': 'Producto eliminado.'}), 200
    except Exception as e:
        return jsonify({'error': 'Error al eliminar el producto.'}), 500

if __name__ == '__main__':
    init_db()
    # Es buena idea imprimir la IP real para que tus compañeros la vean
    print("Servidor Flask encendido.")
    print("Acceso local: http://localhost:3000")
    print("Acceso en red: http://172.18.100.221:3000") 

    # Agregamos host='0.0.0.0' para abrir el servidor a la red local
    app.run(host='0.0.0.0', port=3000, debug=True)