-- Dados iniciais para as consultas com JOIN e para a demonstração do problema N+1.
SET NAMES utf8mb4;  -- garante acentuação correta ao carregar o script
USE biblioteca;

INSERT INTO autores (id, nome, nacionalidade) VALUES
  (1, 'Machado de Assis',  'Brasileira'),
  (2, 'Clarice Lispector', 'Brasileira'),
  (3, 'José Saramago',     'Portuguesa');

INSERT INTO livros (titulo, ano, autor_id) VALUES
  ('Dom Casmurro',                    1899, 1),
  ('Memórias Póstumas de Brás Cubas', 1881, 1),
  ('A Hora da Estrela',               1977, 2),
  ('Ensaio sobre a Cegueira',         1995, 3);
