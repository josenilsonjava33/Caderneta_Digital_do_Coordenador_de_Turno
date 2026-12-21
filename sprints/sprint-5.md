# Relatório da Sprint 5

- **Período Real:** 18 de dezembro de 2026 a 21 de Dezembro
- **Semanas Simuladas:** Semana 9 e Semana 10
- **Estado:** Concluída

---

## 1. Planeamento da Sprint (Sprint Planning)

- **Data da reunião:** 18 de dezembro de 2026
- **Objectivo da Sprint:**  
Concluir a ligação de `relatorios.html`, fechar o relatório final em PDF, executar os testes do MVP e deixar a documentação e o repositório prontos para a apresentação.

**Tarefas selecionadas do Backlog:**

- [ ] Integrar e ligar `relatorios.html` ao *backend* e à base de dados com filtros por período/trimestre, turma e curso ou turno
- [ ] Avaliar e, conforme o tempo, integrar `ano.html` / `mensagens.html` ou manter escopo focado no fecho sólido
- [ ] Alinhar comportamento de consulta para outros cargos (`professor_funcionario`) sem quebrar o fluxo do MVP
- [ ] Executar testes funcionais e de permissões nos fluxos principais e corrigir falhas encontradas
- [ ] Elaborar o relatório final em PDF e rever documentação para a defesa

---

## 2. Reuniões Diárias (Daily Scrum)

### Dia 1 (18 de Dezembro de 2026)

- **Luciano Eduardo:**
  - **O que fiz:** Abri o registo da Sprint 5 e organizei o planeamento inicial.
  - **O que vou fazer:** Participar na frente de *backend* na Sprint 5 se necessário, apoiar nos testes dos fluxos do MVP, revisão da documentação e no relatório final.
  - **Impedimentos:** Nenhum registado até ao momento.

- **Josenilson António (Scrum Master / Developer):**
  - **O que fiz:** 
  - **O que vou fazer:** 
  - **Impedimentos:** 

- **Emerson Lourenço (Developer):**
  - **O que fiz:** Acompanhei o planejamento da Sprint 5.
  - **O que vou fazer:** Acompanhar a resolução das atividades e auxiliar.
  - **Impedimentos:** Nenhum registado até o momento.

- **Domingas Antunes (Developer):**
  - **O que fiz:** 
  - **O que vou fazer:** 
  - **Impedimentos:**

---

### Dia 2 (19 de Dezembro de 2026)

- **Luciano Eduardo:**
  - **O que fiz:** Preparei o rascunho da frente de integração para ligar relatórios, ano letivo e mensagens ao *backend* Flask e ao PostgreSQL.
  - **O que vou fazer:** Integrar relatórios, ano lectivo e mensagens no *backend* Flask.
  - **Impedimentos:** Nenhum registado até ao momento.

- **Josenilson António (Scrum Master / Developer):**
  - **O que fiz:** 
  - **O que vou fazer:** 
  - **Impedimentos:** 

- **Emerson Lourenço (Developer):** 
  - **O que fiz:** Avisei ao grupo que estaria indisponível.
  - **O que vou fazer:** Auxiliar nas atividades da Sprint 5.
  - **Impedimentos:** Dificuldades pessoais.

- **Domingas Antunes (Developer):**
  - **O que fiz:** 
  - **O que vou fazer:** 
  - **Impedimentos:**

---

### Dia 3 (20 de Dezembro de 2026)

- **Luciano Eduardo:**
  - **O que fiz:** Integrei os relatórios (`/relatorios`) ao PostgreSQL (Neon) com filtros reais, adicionei as rotas protegidas de `/ano` e `/mensagens` e removi scripts simulados.
  - **O que vou fazer:** Acompanhar o encerramento da Sprint 5 com a equipa.
  - **Impedimentos:** Ausência de interface de envio de mensagens no *backend* actual.

- **Josenilson António (Scrum Master / Developer):**
  - **O que fiz:** 
  - **O que vou fazer:** 
  - **Impedimentos:** 

- **Emerson Lourenço (Developer):**
  - **O que fiz:** Tirei dúvidas sobre a implementação de certas funcionalidades e adicionei as issues criadas na Sprint 5 para o Quadro Kanban.
  - **O que vou fazer:** Acompanhar e auxiliar no o encerramento da Sprint 5. 
  - **Impedimentos:** Nenhum registado até ao momento.

- **Domingas Antunes (Developer):**
  - **O que fiz:** 
  - **O que vou fazer:** 
  - **Impedimentos:** 

>>>>>> main

## 5. Medidas de Fluxo (Kanban)

* **Trabalho em Curso (WIP máximo atingido):** 3
* **Débito (*Throughput*):** 2 tarefas concluídas e fundidas na `main` durante a Sprint 5 (as issues #71 e #72).
* **Idade do item mais antigo:** 0 dias.
* **Tempo de Ciclo (*Cycle Time*)** (medido do movimento para "Em curso" até ao *merge* na `main`):
   * Issue #72: início Dec 20, 2026, 13:33, *merge* Dec 20, 2026, 15:57 → **144 min**
   * Issue #71: início Dec 20, 2026, 13:30, *merge* Dec 20, 2026, 15:56 → **146 min**
  
* **Média aproximada:**  (144 + 146)÷ 2 =  ≈  145 min por item concluído.

*Como todas as issues foram concluídas em menos de 1 dia, o Tempo de Ciclo é apresentado em horas e minutos.*
