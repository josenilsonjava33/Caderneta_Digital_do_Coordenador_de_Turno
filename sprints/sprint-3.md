# Relatório da Sprint 3

- **Período Real:** 10 de dezembro de 2026 a 13 de Dezembro de 2026
- **Semanas Simuladas:** Semana 5 e Semana 6
- **Estado:** Concluída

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
  - **O que fiz:** Acompanhei o alinhamento da equipa na Sprint 3.
  - **O que vou fazer:** Avançar na modelagem das ocorrências escolares.
  - **Impedimentos:** Alinhamento da estrutura com a equipa.

### Dia 3 (12 de dezembro de 2026)

- **Luciano Eduardo (Product Owner / Developer):**
  - **O que fiz:** Acompanhei o progresso das tarefas da equipa na Sprint 3.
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
  - **O que fiz:** Revisei o fluxo da Sprint 3 e os modelos.
  - **O que vou fazer:** Concluir a modelagem e atualizar o registo da sprint.
  - **Impedimentos:** Espera de definições e revisões no repositório.

  ### Dia 4 (13 de dezembro de 2026)

- **Luciano Eduardo (Product Owner / Developer):**
  - **O que fiz:*.* Acompanhei o fecho das atividades da equipa na Sprint 3 e alinhei com os colegas as prioridades, rotas e divisão das próximas tarefas.
  - **O que vou fazer:** Consolidar os próximos passos com a equipa e avançar no alinhamento e implementação das tarefas da Sprint 4.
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
  - **O que vou fazer:** Avançar para atividades da Sprint 4.
  - **Impedimentos:** Nenhum registado até ao momento.

---

## 5. Medidas de Fluxo (Kanban)

* **Trabalho em Curso (WIP máximo atingido):** 4
* **Débito (*Throughput*):** 5 tarefas concluídas e fundidas na `main` durante a Sprint 2 (as issues #36, #33, #29, #25 e #39); a tarefa pendente de Luciano Eduardo transitou sem ser contabilizada como concluída.
* **Idade do item mais antigo:** 2 dias.
* **Tempo de Ciclo (*Cycle Time*)** (medido do movimento para "Em curso" até ao *merge* na `main`):
   * Issue #36: início Dec 9, 2026, 20:08, *merge* Dec 9, 2026, 20:12 → **4 min**
   * Issue #33: início Dec 9, 2026, 19:03, *merge* Dec 9, 2026, 20:38 → **1 h 35 min**
   * Issue #29: início Dec 7, 2026, 21:23, *merge* Dec 7, 2026, 21:36 → **13 min**
   * Issue #25: início Dec 6, 2026, 21:35, *merge* Dec 6, 2026, 22:19 → **44 min**
   * Issue #39: início Dec 9, 2026, 23:26, *merge* Dec 10, 2026, 00:26 → **54 min** 
 
   * **Média aproximada:** 210 min ÷ 5 ≈  42 min por item concluído.

*Como todas as issues foram concluídas em menos de 1 dia, o Tempo de Ciclo é apresentado em horas e minutos.*

## 3. Revisão da Sprint (Sprint Review)
- **O que foi concluído e apresentado:**
  - Conclusão e adição do Diagrama de Casos de Uso UML pelo Luciano.
  - Implementação das rotas backend de consulta, criação, edição e gestão de turmas e alunos com validação e persistência no PostgreSQL pelo Emerson, bem como estruturação dos modelos das ocorrências escolares.
  - Elaboração da modelagem relacional para ocorrências escolares com suporte a múltiplos alunos (`ocorrencias` e tabela associativa `ocorrencia_alunos`) pela Domingas.
- **Itens não concluídos:**
  - A conclusão dos ecrãs em Bootstrap 5 ligados às rotas/autenticação existentes e a organização/validação completa das issues (`HU01`–`HU09`), etiquetas `MVP` e ordenação/justificação das restantes permanecem em aberto e transitam para a Sprint 4.
- **Feedback:**
  - O diagrama de casos de uso, as rotas/modelos de turmas e alunos e a modelagem relacional de ocorrências com múltiplos alunos consolidam a base do MVP para avançar na Sprint 4 e fechar as pendências de interface e rastreabilidade no GitHub.

---

## 4. Retrospectiva da Sprint (14 de Dezembro de 2026)

- **O que correu bem:**
  - Entrega do Diagrama de Casos de Uso UML no início da sprint e evolução contínua do backend e da modelagem relacional das ocorrências escolares (incluindo suporte a múltiplos alunos).
  - Transparência da equipa ao partilhar dificuldades pessoais, gestão de tempo e necessidades de alinhamento e revisão ao longo da sprint.
- **O que correu mal:**
  - Houve lacunas e registos incompletos ou em várias entradas das *Daily Scrums*.
  - A gestão de tempo face a dificuldades pessoais e à espera de revisões no repositório atrasou o fecho de itens previstos (como a issue das ocorrências no dia 3 e as telas/issues do backlog).
- **Melhoria para a próxima Sprint:**
  - Padronizar e completar de forma consistente os três campos da *Daily Scrum* por todos os membros, antecipar definições e revisões de *pull requests* e ajustar o escopo da Sprint 4 ao tempo real da equipa para fechar as telas em Bootstrap 5.

---

## 5. Medidas de Fluxo (Kanban)

* **Trabalho em Curso (WIP máximo atingido):** 5
* **Débito (*Throughput*):** 5 tarefas concluídas e fundidas na `main` durante a Sprint 3 (as issues #51, #46, #39, #28 e #3).
* **Idade do item mais antigo:** 0 dias.
* **Tempo de Ciclo (*Cycle Time*)** (medido do movimento para "Em curso" até ao *merge* na `main`):
   * Issue #51: início Dec 13, 2026, 23:25, *merge* Dec 14, 2026, 00:01 → **0h 36min**
   * Issue #46: início Dec 13, 2026, 20:03, *merge* Dec 13, 2026, 20:17 → **0h 14min**
   * Issue #39: início Dec 9, 2026, 23:26, *merge* Dec 10, 2026, 00:20 → **0h 54min**
   * Issue #28: início Dec 11, 2026, 20:45, *merge* Dec 11, 2026, 23:30 → **2h 45min**
   * Issue #3: início Dec 11, 2026, 22:41, *merge* Dec 11, 2026, 23:10 → **0h 29min** 
 
   * **Média aproximada:**  298 min ÷ 5 ≈   60 min / ~1h por item concluído.

*Como todas as issues foram concluídas em menos de 1 dia, o Tempo de Ciclo é apresentado em horas e minutos.*
