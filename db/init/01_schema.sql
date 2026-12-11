-- Esquema do banco "biblioteca" (Tarefa 05 - DCT2201 Banco de Dados)
-- Relacionamento 1:N: um autor escreve vários livros; cada livro tem um único autor.
SET NAMES utf8mb4;  -- garante acentuação correta ao carregar o script

CREATE DATABASE IF NOT EXISTS biblioteca CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE biblioteca;

CREATE TABLE IF NOT EXISTS autores (
  id            INT AUTO_INCREMENT PRIMARY KEY,
  nome          VARCHAR(120) NOT NULL,
  nacionalidade VARCHAR(80)
);

CREATE TABLE IF NOT EXISTS livros (
  id       INT AUTO_INCREMENT PRIMARY KEY,
  titulo   VARCHAR(180) NOT NULL,
  ano      INT NOT NULL,
  autor_id INT NOT NULL,
  CONSTRAINT fk_livros_autores FOREIGN KEY (autor_id)
    REFERENCES autores(id)
    ON DELETE CASCADE
);
