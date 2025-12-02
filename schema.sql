CREATE DATABSE IF NOT EXISTS helpdesk;
USE helpdesk

CREATE TABLE IF NOT EXISTIS chamados(
    id INT AUTO_INCREMENT PRIMARY KEY,
    titulo VARCHAR(255),
    status ENUM('Aberto', 'em_progresso', 'fechado') DEFAULT 'aberto'
    criado_em DATETIME DEFAULT CURRENT_TIMESTAMP
);

INSERT INTO chamados (titulo, status) VALUES 
('Erro no login', 'aberto'),
('Impressora Offline', 'fechado'),
('Consulta de SLA', 'em_progresso') 
('Chat offline', 'fechado')
('Alteração de usuario', 'aberto')
('Exclusão de user', 'aberto')
