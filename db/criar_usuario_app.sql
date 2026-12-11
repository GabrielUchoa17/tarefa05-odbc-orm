-- Use este script SOMENTE se estiver reaproveitando o contêiner da Tarefa 03
-- (no docker-compose.yml deste projeto o usuário já é criado automaticamente).
-- Execute como root:  docker exec -i mariadb-server mariadb -uroot -p < db/criar_usuario_app.sql

CREATE USER IF NOT EXISTS 'biblioteca_app'@'%' IDENTIFIED BY 'app_senha';

-- Princípio do menor privilégio: apenas DML no banco biblioteca, sem DDL nem acesso a outros bancos.
GRANT SELECT, INSERT, UPDATE, DELETE ON biblioteca.* TO 'biblioteca_app'@'%';
FLUSH PRIVILEGES;
