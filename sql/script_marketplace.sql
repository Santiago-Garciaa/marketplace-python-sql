-- 1. CREACIÓN DE BASE DE DATOS Y TABLAS

DROP DATABASE IF EXISTS marketplace;
CREATE DATABASE marketplace;
USE marketplace;

-- TABLA USUARIO
CREATE TABLE usuario (
    id_usuario INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    correo VARCHAR(100) NOT NULL UNIQUE,
    password VARCHAR(255) NOT NULL,
    fecha_registro DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- TABLA CATEGORIA
CREATE TABLE categoria (
    id_categoria INT AUTO_INCREMENT PRIMARY KEY,
    nombre_categoria VARCHAR(100) NOT NULL UNIQUE,
    descripcion VARCHAR(255)
);

-- TABLA ARTICULO
CREATE TABLE articulo (
    id_articulo INT AUTO_INCREMENT PRIMARY KEY,
    id_usuario INT NOT NULL,
    id_categoria INT,
    nombre VARCHAR(150) NOT NULL,
    descripcion TEXT,
    estado ENUM('publicado','vendido','pausado') DEFAULT 'publicado',
    precio_inicial INT NOT NULL, -- Usamos INT para evitar decimales en precios grandes
    fecha_publicacion DATETIME DEFAULT CURRENT_TIMESTAMP,
    fecha_limite DATETIME,

    FOREIGN KEY (id_usuario) REFERENCES usuario(id_usuario),
    FOREIGN KEY (id_categoria) REFERENCES categoria(id_categoria)
);

-- TABLA ARTICULO_CATEGORIA
CREATE TABLE articulo_categoria (
    id_articulo INT NOT NULL,
    id_categoria INT NOT NULL,
    PRIMARY KEY (id_articulo, id_categoria),
    FOREIGN KEY (id_articulo) REFERENCES articulo(id_articulo),
    FOREIGN KEY (id_categoria) REFERENCES categoria(id_categoria)
);

-- TABLA OFERTA
CREATE TABLE oferta (
    id_oferta INT AUTO_INCREMENT PRIMARY KEY,
    id_articulo INT NOT NULL,
    id_usuario INT NOT NULL,
    monto INT NOT NULL,
    fecha_oferta DATETIME DEFAULT CURRENT_TIMESTAMP,
    estado_oferta ENUM('activa','cancelada') DEFAULT 'activa',

    FOREIGN KEY (id_articulo) REFERENCES articulo(id_articulo),
    FOREIGN KEY (id_usuario) REFERENCES usuario(id_usuario)
);

-- TABLA COMENTARIO
CREATE TABLE comentario (
    id_comentario INT AUTO_INCREMENT PRIMARY KEY,
    emisor INT NOT NULL,
    receptor INT NOT NULL,
    contenido TEXT NOT NULL,
    calificacion INT,
    fecha_comentario DATETIME DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY (emisor) REFERENCES usuario(id_usuario),
    FOREIGN KEY (receptor) REFERENCES usuario(id_usuario)
);

-- TABLA HISTORIAL
CREATE TABLE historial (
    id_historial INT AUTO_INCREMENT PRIMARY KEY,
    id_articulo INT NOT NULL,
    id_comprador INT NOT NULL,
    id_vendedor INT NOT NULL,
    precio_final INT NOT NULL,
    fecha_venta DATETIME DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY (id_articulo) REFERENCES articulo(id_articulo),
    FOREIGN KEY (id_comprador) REFERENCES usuario(id_usuario),
    FOREIGN KEY (id_vendedor) REFERENCES usuario(id_usuario)
);


-- 2. INSERCIÓN DE DATOS

-- USUARIOS
INSERT INTO usuario (nombre, correo, password) VALUES
('Juan Pérez', 'juan@example.com', '12345'),
('María Gómez', 'maria@example.com', 'abcd1234'),
('Carlos Ruiz', 'carlos@example.com', 'pass789'),
('Luisa Fernández', 'luisa@example.com', 'pass321'),
('Andrés Torres', 'andres@example.com', 'a12345'),
('Sofía Martínez', 'sofia@example.com', 's4321'),
('David Ramírez', 'david@example.com', 'david987'),
('Camila Soto', 'camila@example.com', 'camilapass');

-- CATEGORÍAS
INSERT INTO categoria (nombre_categoria, descripcion) VALUES
('Tecnología', 'Artículos electrónicos y dispositivos'),
('Hogar', 'Productos para el hogar'),
('Moda', 'Prendas de vestir'),
('Deportes', 'Equipos y accesorios deportivos'),
('Libros', 'Libros y material educativo');

-- ARTÍCULOS
INSERT INTO articulo (id_usuario, id_categoria, nombre, descripcion, estado, precio_inicial, fecha_publicacion, fecha_limite) VALUES
(1, 1, 'Laptop Dell', 'Laptop usada en buen estado', 'publicado', 1200000, NOW(), DATE_ADD(NOW(), INTERVAL 7 DAY)),
(2, 3, 'Chaqueta de cuero', 'Chaqueta casi nueva', 'publicado', 450000, NOW(), DATE_ADD(NOW(), INTERVAL 10 DAY)),
(3, 2, 'Lavadora LG', 'Lavadora en excelente estado', 'publicado', 1800000, NOW(), DATE_ADD(NOW(), INTERVAL 5 DAY)),
(4, 4, 'Bicicleta MTB', 'Bicicleta todo terreno', 'publicado', 600000, NOW(), DATE_ADD(NOW(), INTERVAL 15 DAY)),
(5, 5, 'Libro de Python', 'Libro de programación Python', 'publicado', 50000, NOW(), DATE_ADD(NOW(), INTERVAL 20 DAY)),
(6, 1, 'Smartphone Samsung', 'Teléfono nuevo', 'publicado', 900000, NOW(), DATE_ADD(NOW(), INTERVAL 12 DAY)),
(7, 3, 'Zapatos deportivos', 'Zapatos talla 42', 'publicado', 120000, NOW(), DATE_ADD(NOW(), INTERVAL 8 DAY)),
(8, 2, 'Sofá 3 puestos', 'Sofá en buen estado', 'publicado', 300000, NOW(), DATE_ADD(NOW(), INTERVAL 30 DAY));

-- VINCULACIÓN ARTÍCULO-CATEGORÍA
INSERT INTO articulo_categoria (id_articulo, id_categoria) VALUES
(1, 1), (2, 3), (3, 2), (4, 4), (5, 5), (6, 1), (7, 3), (8, 2);

-- OFERTAS
INSERT INTO oferta (id_articulo, id_usuario, monto) VALUES
(1, 2, 1300000),
(1, 3, 1350000),
(3, 1, 2000000),
(4, 5, 650000),
(6, 7, 950000),
(7, 2, 140000);

-- HISTORIAL
INSERT INTO historial (id_articulo, id_comprador, id_vendedor, precio_final) VALUES
(3, 1, 3, 2000000),
(5, 6, 5, 50000),
(7, 2, 7, 140000);

-- COMENTARIOS
INSERT INTO comentario (emisor, receptor, contenido, calificacion) VALUES
(1, 2, 'Excelente vendedor, muy recomendado.', 5),
(2, 3, 'Buen comprador, todo sin problemas.', 4),
(3, 1, 'Producto en buen estado, gracias.', 5),
(4, 5, 'Entrega rápida, satisfecho.', 5),
(6, 7, 'Artículos según lo descrito.', 4),
(8, 1, 'Transacción sin inconvenientes.', 5);