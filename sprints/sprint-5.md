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
  - **O que fiz:** Apoiei na abertura da Sprint 5
  - **O que vou fazer:** Identificar e analisar as possíveis falhas nas interfaces após a ligação à base de dados.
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
  - **O que fiz:** Identifiquei e analisei as possíveis falhas nas interfaces após a ligação à base de dados.
  - **O que vou fazer:** Proceder à melhoria das interfaces, com base nas falhas identificadas.
  - **Impedimentos:** Problemas de saúde.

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
  - **O que fiz:** Comecei à melhoria das interfaces, com base nas falhas identificadas.
  - **O que vou fazer:** Terminar à melhoria das interfaces.
  - **Impedimentos:** Nenhum impedimento

- **Emerson Lourenço (Developer):**
  - **O que fiz:** Tirei dúvidas sobre a implementação de certas funcionalidades e adicionei as issues criadas na Sprint 5 para o Quadro Kanban.
  - **O que vou fazer:** Acompanhar e auxiliar no o encerramento da Sprint 5. 
  - **Impedimentos:** Nenhum registado até ao momento.

- **Domingas Antunes (Developer):**
  - **O que fiz:** 
  - **O que vou fazer:** 
  - **Impedimentos:** Nenhum impedimento

---

### Dia 4 (21 de Dezembro de 2026)

- **Luciano Eduardo:**
  - **O que fiz:** Acompanhei o fecho da Sprint 5 com a equipa, revi e fechei os pontos pendentes do *Pull Request* referentes à integração de relatórios, ano lectivo e caixa de mensagens protegida, e alinhei o adiamento do envio de mensagens.
  - **O que vou fazer:** Validar a versão final integrada após o *merge* na `main` e apoiar na preparação da documentação final.
  - **Impedimentos:** Nenhum impedimento activo para o encerramento da Sprint 5.
  
- **Josenilson António (Scrum Master / Developer):**
  - **O que fiz:** TErminei à melhoria das interfaces, com base nas falhas identificadas e acompanhei o fecho da Sprint 5 com a equipa.
  - **O que vou fazer:** Validar a versão final integrada após o *merge* na `main` e apoiar na preparação da documentação final.
  - **Impedimentos:** Nenhum impedimento.

- **Emerson Lourenço (Developer):**
  - **O que fiz:** Acompanhei o encerramento da sprint 5 e fiz o release da Sprint 5.
  - **O que vou fazer:** Acompanhar e auxiliar na documentação final.
  - **Impedimentos:** Nenhum registado até ao momento.

- **Domingas Antunes (Developer):**
  - **O que fiz:** 
  - **O que vou fazer:** 
  - **Impedimentos:**

---

## 3. Revisão da Sprint (Sprint Review)
- **O que foi concluído e apresentado:**
  - Integração real de `/relatorios` e `frontend/relatorios.html` com o *backend* Flask e PostgreSQL (Neon), incluindo filtros por trimestre, turma e estado, indicadores reais, tabela por turma e remoção do `ecras.js`.
  - Criação e proteção das rotas `/ano` e `/mensagens` com controlo de acesso por perfil e remoção de *scripts* simulados.
  - Organização das entregas em *commits* separados por ficheiro numa *branch* dedicada fora da `main`, preservando o `.env` fora do controlo de versões e validando o comportamento entre perfis (`coordenador@escola.co.ao` vs. `direcao@escola.co.ao`).
- **Itens não concluídos:**
  - Envio de mensagens por coordenadores (ausência de tabela/modelo, rota `POST /mensagens/nova` e interface no *backend* actual.
  - Botão/fluxo dedicado de abertura de novo ano letivo com entidade própria.
- **Feedback:**
  - A Sprint 5 encerra com os módulos de relatórios, ano lectivo e caixa de mensagens alinhados ao estado real do *backend*, deixando decisões de escopo futuro explícitas para a equipa.

---

## 4. Retrospectiva da Sprint (21 de dezembro de 2026)

- **O que correu bem:**
  - Ligação efectiva dos relatórios aos dados reais da base e limpeza dos *scripts* estáticos nas vistas adicionais.
  - Histórico de *commits* limpo na *branch* de trabalho, segurança do `.env` e verificação objetiva das limitações do modelo atual antes do fecho.
- **O que correu mal:**
  - Desalinhamento prévio entre a expectativa de envio de mensagens e o que existia de facto no modelo relacional.
- **Melhoria para a próxima fase:**
  - Levantar cedo os requisitos de modelo e rotas `POST` antes de fechar o escopo da *issue*, e documentar no *backlog* as evoluções de `Mensagem` e `AnoLetivo` com responsáveis definidos antes do *merge* final.

---

## 5. Medidas de Fluxo (Kanban)

* **Trabalho em Curso (WIP máximo atingido):** 3
* **Débito (*Throughput*):** 2 tarefas concluídas e fundidas na `main` durante a Sprint 5 (as issues #71 e #72).
* **Idade do item mais antigo:** 0 dias.
* **Tempo de Ciclo (*Cycle Time*)** (medido do movimento para "Em curso" até ao *merge* na `main`):
   * Issue #72: início Dec 20, 2026, 13:33, *merge* Dec 20, 2026, 15:57 → **144 min**
   * Issue #71: início Dec 20, 2026, 13:30, *merge* Dec 20, 2026, 15:56 → **146 min**
  
* **Média aproximada:**  (144 + 146)÷ 2 =  ≈  145 min por item concluído.

*Como todas as issues foram concluídas em menos de 1 dia, o Tempo de Ciclo é apresentado em horas e minutos.*
