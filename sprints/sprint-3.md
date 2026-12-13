# Relatório da Sprint 3

- **Período Real:** 10 de dezembro de 2026 a 13 de Dezembro de 2026
- **Semanas Simuladas:** Semana 5 e Semana 6
- **Estado:** Em Curso

---

## 1. Planeamento da Sprint (Sprint Planning)

- **Data da reunião:** 10 de dezembro de 2026
- **Objetivo da Sprint:**  
Concluir o Diagrama de Casos de Uso UML e os ecrãs em falta da Sprint 2, consolidar a rastreabilidade das Histórias de Utilizador no GitHub e avançar na implementação dos módulos do MVP (estrutura académica, gestão de alunos e fluxo base de ocorrências/medidas).

**Tarefas selecionadas do Backlog:**

- [ ] Concluir e adicionar o Diagrama de Casos de Uso UML em `docs/diagramas/` 
- [ ] Concluir os ecrãs da interface em Bootstrap 5 e ligar às rotas/autenticação existentes
- [ ] Organizar e validar as issues das Histórias de Utilizador (`HU01`–`HU09`), etiquetas `MVP` e ordenação/justificação das restantes
- [ ] Avançar na estruturação e ligação das tabelas PostgreSQL e fluxos centrais do MVP (turnos/cursos/classes/turmas, alunos e ocorrências/medidas)

---

## 2. Reuniões Diárias (Daily Scrum)

### Dia 1 (10 de dezembro de 2026)

- **Luciano Eduardo (Product Owner / Developer):**
  - **O que fiz:** Abri o registo da Sprint 3 e organizei o planeamento inicial com as pendências.
  - **O que vou fazer:** Avançar na estrutura do Diagrama de Casos de Uso UML e alinhar com a equipa a prioridade imediata do MVP e os próximos passos das telas e rotas.
  - **Impedimentos:**  Nenhum registado até ao momento.

- **Josenilson António (Scrum Master / Developer):**
  - **O que fiz:** Acompanhei o encerramento da Sprint 2 e o arranque da Sprint 3.
  - **O que vou fazer:** 
  - **Impedimentos:** Nenhum registado até ao momento.

- **Emerson Lourenço (Developer):**
  - **O que fiz:** Acompanhei o encerramento da Sprint 2 e o arranque da Sprint 3.
  - **O que vou fazer:*Implementar as operações de consulta e criação de turmas e alunos no backend, assegurando o controlo de acesso por perfil* 
  - **Impedimentos:** Nenhum registado até ao momento.

- **Domingas Neto (Developer):**
  - **O que fiz:** Acompanhei o encerramento da Sprint 2 e o arranque da Sprint 3.
  - **O que vou fazer:** Elaborar a modelagem relacional para as ocorrências escolares com suporte a múltiplos alunos* 
  - **Impedimentos:** Nenhum registado até ao momento.
 
---

### Dia 2 (11 de dezembro de 2026)

- **Luciano Eduardo (Product Owner / Developer):**
  - **O que fiz:** Concluí e adicionei o Diagrama de Caso de Uso.
  - **O que vou fazer:** Alinhar com a equipa os próximos passos das telas, rotas e funcionalidades do MVP na Sprint 3.
  - **Impedimentos:**  Nenhum registado até ao momento.

- **Josenilson António (Scrum Master / Developer):**
  - **O que fiz:** 
  - **O que vou fazer:** 
  - **Impedimentos:** Nenhum registado até ao momento.

- **Emerson Lourenço (Developer):**
  - **O que fiz:* Programei as rotas backend de listagem, cadastro, edição e gestão de turmas e alunos com validação e persistência no PostgreSQL.* 
  - **O que vou fazer:* Estruturar os modelos para as ocorrências escolares (`Ocorrencia` e tabela associativa `ocorrencia_alunos`).* 
  - **Impedimentos:** Nenhum registado até ao momento.

- **Domingas Antunes (Developer):**
  - **O que fiz:** Não houve registo de avanço técnico neste dia enquanto aguardava alinhamento da equipa sobre a estrutura das ocorrências e a definição dos próximos passos no fluxo do projeto.
  - **O que não fiz:** Não criei ficheiros SQL nem abri branch ou Pull Request neste dia por falta de definição concluída sobre o desenho da funcionalidade.
  - **Impedimentos:** Alinhamento pendente da estrutura/requisitos da funcionalidade com a equipa antes de avançar para a implementação.

### Dia 3 (12 de dezembro de 2026)

- **Luciano Eduardo (Product Owner / Developer):**
  - **O que fiz:** .
  - **O que vou fazer:** Alinhar com a equipa os próximos passos das telas, rotas e funcionalidades do MVP na Sprint 3.
  - **Impedimentos:**  Nenhum registado até ao momento.

- **Josenilson António (Scrum Master / Developer):**
  - **O que fiz:** 
  - **O que vou fazer:** 
  - **Impedimentos:** Nenhum registado até ao momento.

- **Emerson Lourenço (Developer):**
  - **O que fiz:* Avisei a equipa sobre o que ficou por terminar* 
  - **O que vou fazer:* Concluir a issue associada as ocorrencias escolares* 
  - **Impedimentos:** Gerência de tempo e dificuldades pessoais.

- **Domingas Antunes (Developer):**
  - **O que fiz:** Mantive o acompanhamento do contexto do projeto e preparei-me para retomar as tarefas de modelagem e gestão no GitHub, registando o ponto de situação de forma retroativa.
  - **O que não fiz:** Não concluí a entrega da modelagem de ocorrências nem atualizei o registo da sprint neste dia, por ter concentrado o registo e o fecho das etapas posteriormente.
  - **Impedimentos:** Sequência de revisões/integrações no repositório e necessidade de consolidar o registo da sprint antes do encerramento.

  ### Dia 4 (13 de dezembro de 2026)

- **Luciano Eduardo (Product Owner / Developer):**
  - **O que fiz:*.* 
  - **O que vou fazer:** Alinhar com a equipa os próximos passos das telas, rotas e funcionalidades do MVP na Sprint 3.
  - **Impedimentos:**  Nenhum registado até ao momento.

- **Josenilson António (Scrum Master / Developer):**
  - **O que fiz:*.* 
  - **O que vou fazer:*.* 
  - **Impedimentos:** Nenhum registado até ao momento.

- **Emerson Lourenço (Developer):**
  - **O que fiz:* Estruturei os modelos para as ocorrências escolares e acompanhei o encerracemento da Sprint 3.* 
  - **O que vou fazer:* Avançar nas tarefas da Sprint 4* 
  - **Impedimentos:** Nenhum registado até ao momento.

- **Domingas Antunes (Developer):**
 - **O que fiz:**  Elaborei a modelagem relacional das ocorrências escolares com suporte a múltiplos alunos (`ocorrencias` e `ocorrencia_alunos`).
  - **O que vou fazer:** Atualizar o ficheiro `sprints/sprint-3.md` com o registo da atividade e a justificação dos dias sem registo.
  - **Impedimentos:** Nenhum registado até ao momento.
