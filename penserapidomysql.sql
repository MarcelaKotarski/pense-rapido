create database pense_rapido;
use pense_rapido;

create table perguntas(
id int auto_increment not null,
perguntas varchar(255) not null,
respostas text not null,
categoria varchar(255) not null,
primary key(id)
);

alter table perguntas add categoria varchar(255) not null;

INSERT INTO perguntas (perguntas, respostas, categoria) VALUES
('Qual é o tipo de manutenção voltada a corrigir erros?', 'Corretiva', 'Manutenção de Software'),
('Qual métrica mede o tempo médio para resolver um defeito?', 'MTTR', 'Manutenção de Software'),
('O que diferencia falha de defeito?', 'Defeito está no código, falha é a execução incorreta', 'Manutenção de Software');

select * from perguntas; 

delete from perguntas where id = 8;