# Requisitos do Sistema - Caderneta Digital do Coordenador de Turno

## 1. Visão Geral
Aplicação web responsiva para apoiar o coordenador de turno de uma escola de ensino médio industrial no registo e acompanhamento de turmas, alunos, ocorrências escolares, medidas aplicadas e reuniões com encarregados de educação.

---

## 2. Requisitos Funcionais (RF)

* **RF01 — Autenticação e Perfis de Acesso:** O sistema deve permitir iniciar sessão com diferentes perfis (Coordenador de Turno, Director de Turma/Professor e Administração), limitando cada perfil às suas permissões.
* **RF02 — Gestão de Turmas e Alunos:** O sistema deve permitir registar, consultar e atualizar turmas, alunos e dados de contacto dos respetivos encarregados de educação.
* **RF03 — Registo de Ocorrências:** O sistema deve permitir registar ocorrências disciplinares ou académicas (data, turno, tipo, descrição e gravidade), podendo associar um ou vários alunos à mesma ocorrência.
* **RF04 — Aplicação de Medidas:** O sistema deve permitir registar medidas aplicadas na sequência de uma ocorrência (advertência, convocatória, encaminhamento, etc.) e acompanhar o seu estado (pendente, em curso ou concluída).
* **RF05 — Reuniões e Atendimentos:** O sistema deve permitir agendar e registar reuniões ou contactos com encarregados de educação, indicando presença e resumo do que foi tratado.
* **RF06 — Histórico Individual do Aluno:** O sistema deve apresentar o histórico completo de ocorrências, medidas aplicadas e reuniões de cada aluno, com filtros por data, turma ou tipo.
* **RF07 — Consultas e Relatórios Simples:** O sistema deve permitir filtrar ocorrências por período, turma ou turno e exportar/visualizar resumos básicos de acompanhamento.

---

## 3. Regras de Negócio (RN)

* **RN01:** Toda ocorrência registada deve estar ligada a pelo menos um aluno e a uma turma ativa.
* **RN02:** Uma medida aplicada deve estar associada a uma ocorrência registada previamente.
* **RN03:** Todos os dados utilizados nos testes e demonstrações do sistema devem ser estritamente fictícios.

---

## 4. Requisitos Não Funcionais (RNF)
