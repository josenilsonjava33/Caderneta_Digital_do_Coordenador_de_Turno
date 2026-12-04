# Requisitos do Sistema — Caderneta Digital do Coordenador de Turno

## 1. Visão Geral

Aplicação web responsiva para apoiar o coordenador de turno de uma escola de ensino médio industrial no registo e acompanhamento de turmas, alunos, ocorrências escolares, medidas aplicadas e reuniões com encarregados de educação.

---

## 2. Requisitos Funcionais (RF)

* **RF01 — Autenticação e Perfis de Acesso:** O sistema deve permitir iniciar sessão com diferentes perfis (Coordenador de Turno, Diretor de Turma/Professor e Administração), restringindo o acesso de cada perfil às respetivas permissões.

* **RF02 — Gestão de Turmas e Alunos:** O sistema deve permitir registar, consultar e atualizar turmas, alunos e os contactos dos respetivos encarregados de educação.

* **RF03 — Registo de Ocorrências:** O sistema deve permitir registar ocorrências disciplinares ou académicas (com data, turno, tipo, descrição e gravidade), permitindo associar um ou vários alunos à mesma ocorrência.

* **RF04 — Aplicação de Medidas:** O sistema deve permitir registar medidas aplicadas na sequência de uma ocorrência (advertência, convocatória, encaminhamento, etc.) e acompanhar o seu estado (pendente, em curso ou concluída).

* **RF05 — Reuniões e Atendimentos:** O sistema deve permitir agendar e registar reuniões ou contactos com encarregados de educação, indicando a presença e o resumo do que foi tratado.

* **RF06 — Histórico Individual do Aluno:** O sistema deve apresentar o histórico completo de ocorrências, medidas aplicadas e reuniões de cada aluno, com filtros por data, turma ou tipo.

* **RF07 — Consultas e Relatórios Simples:** O sistema deve permitir filtrar ocorrências por período, turma ou turno e visualizar ou exportar resumos básicos de acompanhamento.

---

## 3. Regras de Negócio (RN)

* **RN01:** Toda a ocorrência registada deve estar associada a, pelo menos, um aluno e a uma turma ativa.

* **RN02:** Uma medida aplicada deve estar sempre associada a uma ocorrência registada previamente.

* **RN03:** Todos os dados utilizados nos testes e demonstrações do sistema devem ser estritamente fictícios.

---

## 4. Requisitos Não Funcionais (RNF)

Os requisitos não funcionais definem os critérios de qualidade, restrições e regras técnicas que o sistema deve cumprir, organizados segundo a classificação de Ian Sommerville (Requisitos de Produto, Organizacionais e Externos).

### 4.1 Requisitos de Usabilidade e Interface (Produto)

* **RNF01 — Responsividade e Adaptação:** A interface deve adaptar-se automaticamente a ecrãs de computador e telemóvel, mantendo a legibilidade de formulários e tabelas sem scroll horizontal desnecessário.  
  *Fonte:* Enunciado do Lab #02, Secção 5 («Tecnologias e ferramentas»).

* **RNF02 — Clareza de Formulários e Prevenção de Erros:** Todos os campos de formulário (registo de alunos, ocorrências e medidas) devem ter etiquetas claras e visíveis, indicando os campos obrigatórios e exibindo mensagens de erro que expliquem como corrigir dados inválidos ou em falta antes da submissão.  
  *Fonte:* Nielsen (10 Heurísticas de Usabilidade — Heurística 5: Prevenção de erros e Heurística 9: Ajudar a reconhecer e recuperar de erros).

* **RNF03 — Facilidade de Aprendizagem:** O coordenador de turno deve conseguir registar uma ocorrência escolar simples em menos de 3 minutos na primeira utilização, sem necessidade de formação técnica prévia.  
  *Fonte:* Sommerville (Engenharia de Software, 10.ª ed., Cap. 4 — Métrica de Usabilidade: tempo de aprendizagem).

### 4.2 Requisitos de Acessibilidade (Produto)

* **RNF04 — Contraste Visual Suficiente:** O texto e os botões da aplicação devem ter um rácio de contraste visual mínimo de 4,5:1 em relação à cor de fundo, garantindo leitura confortável em ambientes com pouca luz ou em ecrãs de telemóvel com brilho reduzido.  
  *Fonte:* WCAG 2.2 do W3C (Critério de Sucesso 1.4.3: Contraste Mínimo).

* **RNF05 — Navegação Integral por Teclado:** Todas as funcionalidades do sistema (botões, menus e campos de formulário) devem poder ser acedidas e operadas exclusivamente através do teclado (como Tab e Enter), sem necessidade de rato.  
  *Fonte:* WCAG 2.2 do W3C (Diretriz 2.1: Acessível por Teclado).

### 4.3 Requisitos de Desempenho e Eficiência (Produto)

* **RNF06 — Tempo de Resposta:** Em condições normais de rede local ou dados móveis, as páginas e a pesquisa do histórico individual de alunos devem carregar em menos de 3 segundos.  
  *Fonte:* Sommerville (Engenharia de Software, 10.ª ed., Cap. 4 — Métrica de Desempenho: tempo de resposta).

* **RNF07 — Persistência e Integridade de Dados:** Os dados de turmas, alunos e ocorrências devem ser guardados de forma estruturada numa base de dados relacional (PostgreSQL), garantindo que nenhuma informação gravada se perca em caso de reinício do servidor.  
  *Fonte:* Enunciado do Lab #02, Secção 5 («Guardar os dados»).

### 4.4 Requisitos de Segurança e Controlo de Acesso (Produto e Externos)

* **RNF08 — Armazenamento Seguro de Palavras-passe:** Nenhuma palavra-passe de utilizador deve ser guardada em texto simples. O sistema deve aplicar obrigatoriamente um algoritmo de hash criptográfico seguro (PBKDF2 ou Scrypt) antes de gravar as credenciais na base de dados.  
  *Fonte:* Enunciado do Lab #02, Secção 5 («Segurança mínima») e Sommerville (Cap. 4 — Segurança).

* **RNF09 — Controlo de Acesso Baseado em Perfis:** Cada utilizador só pode visualizar e executar as ações permitidas ao seu perfil (ex.: apenas o Administrador gere contas e turmas; o Coordenador regista e acompanha ocorrências; o Professor consulta apenas os alunos da sua turma).  
  *Fonte:* Enunciado do Lab #02, Secção 5 («Segurança mínima»).

* **RNF10 — Proteção de Dados Pessoais e Dados Fictícios:** Em cumprimento da legislação angolana, todos os nomes, contactos de encarregados e registos disciplinares utilizados durante o desenvolvimento, testes e demonstração do sistema devem ser estritamente fictícios.  
  *Fonte:* Lei n.º 22/11, de 17 de junho (Lei da Proteção de Dados Pessoais de Angola) e Enunciado do Lab #02, Secção 6.

### 4.5 Requisitos Organizacionais e Tecnológicos (Processo)

* **RNF11 — Arquitetura e Tecnologias de Base:** A aplicação deve ser desenvolvida em Python (com a framework Flask), usando HTML5 e Bootstrap 5 na interface, assegurando execução local sem dependências externas complexas.  
  *Fonte:* Enunciado do Lab #02, Secção 5 («Tecnologias e ferramentas»).

* **RNF12 — Rastreabilidade e Gestão de Versões:** Todo o código e documentação devem ser geridos exclusivamente através de branches e Pull Requests no GitHub, com acompanhamento das tarefas no quadro Kanban do GitHub Projects, mantendo as evidências de cada sprint.  
  *Fonte:* Enunciado do Lab #02, Secções 5 e 6 («Organização do trabalho»).

## 5. Requisitos de Utilizador

## 6. Requisitos de Sistema