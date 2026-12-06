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

## 5. Requisitos de Utilizador (RU)

Os requisitos de utilizador descrevem, em linguagem simples, os serviços que o coordenador de turno e a comunidade escolar esperam da plataforma. Os itens assinalados com **[MVP]** compõem o produto mínimo obrigatório da entrega:

* **RU01 — Autenticação e Controlo de Acesso [MVP]:** O utilizador deve conseguir iniciar sessão com identificador e palavra-passe, acedendo apenas aos módulos e dados autorizados para o seu perfil.
* **RU02 — Gestão de Utilizadores e Permissões:** O administrador deve conseguir criar, editar e desativar contas, bem como associar perfis de acesso aos funcionários da instituição.
* **RU03 — Gestão Académica Base (Turnos, Cursos, Classes e Turmas) [MVP]:** O utilizador autorizado deve conseguir registar e consultar os turnos (Manhã, Tarde), cursos técnicos, classes (10.ª a 13.ª) e turmas da instituição de ensino médio industrial.
* **RU04 — Gestão de Alunos [MVP]:** O coordenador de turno deve conseguir registar, atualizar, pesquisar e consultar os dados dos alunos e a respetiva associação à turma.
* **RU05 — Gestão de Encarregados de Educação:** O coordenador deve conseguir registar encarregados de educação com os respetivos contactos e associá-los a um ou mais alunos.
* **RU06 — Registo de Ocorrências Escolares [MVP]:** O coordenador deve conseguir registar ocorrências disciplinares com indicação de data, hora, local (ex.: sala de aula, pátio no intervalo), descrição pormenorizada dos factos e associação de um ou vários alunos (mesmo de turmas ou cursos distintos).
* **RU07 — Registo de Testemunhas e Intervenientes:** O coordenador deve conseguir associar a uma ocorrência outros intervenientes e testemunhas presenciais (professores e funcionários).
* **RU08 — Aplicação e Acompanhamento de Medidas Disciplinares [MVP]:** O coordenador deve conseguir registar as medidas e decisões aplicadas a cada aluno envolvido numa ocorrência, acompanhando o respetivo cumprimento ao longo do tempo.
* **RU09 — Contactos e Agendamento de Reuniões com Encarregados:** O coordenador deve conseguir registar o histórico de contactos efetuados aos encarregados, agendar reuniões presenciais de acompanhamento e registar notificações ou lembretes.
* **RU10 — Consulta do Histórico Individual do Aluno [MVP]:** O coordenador deve conseguir consultar o histórico consolidado e cronológico de um aluno específico (ocorrências em que se envolveu, medidas aplicadas, estado de cumprimento e reuniões realizadas).
* **RU11 — Relatórios e Indicadores Periódicos:** O coordenador e a direção devem conseguir gerar resumos operacionais e indicadores (como o total de ocorrências por turma ou curso no final do trimestre e a taxa de cumprimento de medidas).

---

## 6. Requisitos do Sistema (RS)

### 6.1 Requisitos Funcionais do Sistema (RF)

* **RF01 — Mecanismo de Autenticação Segura e Autorização:** O sistema deve autenticar utilizadores através de e-mail/identificador e palavra-passe (guardada obrigatoriamente com hash criptográfico seguro, nunca em texto simples), bloqueando no servidor o acesso a rotas e ações não autorizadas ao perfil do utilizador.
* **RF02 — Validação e Integridade de Dados:** O sistema deve validar no cliente e no servidor todos os campos obrigatórios ao criar ou editar registos de alunos, turmas, ocorrências e medidas disciplinares, rejeitando submissões vazias ou inconsistentes.
* **RF03 — Associação N:M de Ocorrências e Múltiplos Alunos:** O sistema deve implementar uma relação muitos-para-muitos (N:M) entre ocorrências e alunos, permitindo associar vários estudantes e registar múltiplos intervenientes ou testemunhas na mesma ocorrência.
* **RF04 — Ciclo de Vida e Estado das Medidas Disciplinares:** O sistema deve permitir associar uma ou mais medidas a uma ocorrência e aos respetivos alunos, controlando o seu estado através de opções fixas (`Pendente`, `Em cumprimento`, `Cumprida`, `Não cumprida`), com registo da data de aplicação e de conclusão.
* **RF05 — Agregação e Consulta Cronológica de Histórico:** O sistema deve consultar e consolidar por ordem cronológica todo o percurso disciplinar e de acompanhamento de um estudante selecionado.
* **RF06 — Filtragem Parametrizada de Registos:** O sistema deve disponibilizar consultas com filtros combinados por aluno, turma, curso, turno, intervalo de datas/trimestre e estado da medida.
* **RF07 — Gestão de Contactos e Indicadores (Módulos Complementares):** O sistema deve manter o registo relacional de encarregados de educação associados aos educandos, guardar notas de reuniões realizadas e calcular totais estatísticos agrupados por turma e período letivo.

### 6.2 Requisitos Não Funcionais do Sistema (RNF)

Os critérios de qualidade, restrições arquiteturais e diretrizes técnicas organizam-se segundo as normas de referência da disciplina (Sommerville, Nielsen, WCAG 2.2 do W3C e legislação angolana):

#### Usabilidade e Interface (Heurísticas de Nielsen)

* **RNF01 — Responsividade e Adaptação Móvel:** A interface Web deve adaptar-se automaticamente a ecrãs de computador e telemóvel (design responsivo), mantendo a legibilidade e usabilidade dos formulários e tabelas sem scroll horizontal indesejado.
  * *Fonte:* Enunciado do Lab #02, Secção 5; Nielsen (Heurística 8: Design estético e minimalista).
* **RNF02 — Clareza de Formulários e Prevenção de Erros:** Todos os campos de introdução de dados devem conter etiquetas explícitas e visíveis, indicando os campos obrigatórios e exibindo mensagens claras que ajudem a corrigir os erros antes da submissão à base de dados.
  * *Fonte:* Nielsen (Heurística 5: Prevenção de erros e Heurística 9: Ajudar a reconhecer e recuperar de erros).
* **RNF03 — Facilidade e Eficiência de Aprendizagem:** O coordenador de turno deve conseguir registar uma ocorrência escolar completa em menos de 3 minutos na primeira utilização, sem necessidade de manual complexo ou formação técnica prévia.
  * *Fonte:* Sommerville (Engenharia de Software, 10.ª ed., Cap. 4 — Métricas de Usabilidade).

#### Acessibilidade (Diretrizes WCAG 2.2 / W3C)

* **RNF04 — Contraste Visual de Leitura:** O texto e os elementos gráficos informativos da aplicação devem respeitar um rácio de contraste visual mínimo de 4,5:1 em relação à cor de fundo, assegurando leitura nítida mesmo em ecrãs com pouca luminosidade.
  * *Fonte:* WCAG 2.2 do W3C (Critério de Sucesso 1.4.3: Contraste Mínimo).
* **RNF05 — Operação Integral via Teclado:** Todas as funcionalidades do sistema, menus e botões devem ser utilizáveis exclusivamente através do teclado (usando as teclas `Tab` e `Enter`), garantindo acessibilidade sem rato.
  * *Fonte:* WCAG 2.2 do W3C (Diretriz 2.1: Acessível por Teclado).

#### Desempenho e Persistência

* **RNF06 — Tempo de Resposta e Carregamento:** Em condições normais de rede local ou dados móveis, o carregamento das páginas e a consulta do histórico de alunos devem ocorrer em menos de 3 segundos.
  * *Fonte:* Sommerville (Cap. 4 — Métricas de Desempenho).
* **RNF07 — Persistência Relacional Segura:** Os dados operacionais devem ser guardados numa base de dados relacional (PostgreSQL na nuvem), garantindo transações atómicas (ACID) e impedindo perda de dados em caso de reinício do servidor.
  * *Fonte:* Enunciado do Lab #02, Secção 5 («Guardar os dados»).

#### Segurança, Privacidade e Processo

* **RNF08 — Armazenamento Seguro de Palavras-passe:** Nenhuma palavra-passe de acesso pode ser guardada em texto simples; o sistema deve aplicar algoritmos de hash irreversível (PBKDF2 ou Scrypt) antes de gravar as credenciais na base de dados.
  * *Fonte:* Enunciado do Lab #02, Secção 5 («Segurança mínima»); Sommerville (Cap. 4).
* **RNF09 — Controlo de Acesso Baseado em Perfis (RBAC):** O sistema deve aplicar autorização rigorosa no servidor, garantindo que cada utilizador só visualize e execute as rotas permitidas ao seu perfil de acesso.
  * *Fonte:* Enunciado do Lab #02, Secção 5 («Segurança mínima»).
* **RNF10 — Proteção Legal de Dados Pessoais (Dados Fictícios):** Todos os nomes de alunos, turmas, encarregados e registos disciplinares usados e demonstrados no sistema devem ser estritamente fictícios, respeitando a legislação de privacidade em vigor em Angola.
  * *Fonte:* Lei n.º 22/11, de 17 de junho (Lei da Proteção de Dados Pessoais de Angola); Enunciado do Lab #02, Secção 6.
* **RNF11 — Arquitetura de Referência:** A aplicação deve ser desenvolvida em Python com a microframework Flask, templates Jinja2 e estilos em Bootstrap 5, assegurando execução local autónoma a partir das instruções do `README.md`.
  * *Fonte:* Enunciado do Lab #02, Secção 5 («Tecnologias e ferramentas»).
* **RNF12 — Rastreabilidade e Gestão de Versões:** O desenvolvimento e a evolução do código e da documentação devem seguir o fluxo de branches, revisões obrigatórias em Pull Requests e controlo de iterações pelo quadro Kanban no GitHub Projects.
  * *Fonte:* Enunciado do Lab #02, Secções 5 e 6 («Organização do trabalho»).

  ---
 
 ## 7. Atores e Perfis de Utilização

Apresentam-se os perfis de acesso na aplicação e os intervenientes externos relevantes:

- **Coordenador de Turno (Utilizador Principal / Núcleo do MVP):** Responsável por gerir ocorrências disciplinares, associar alunos e testemunhas/intervenientes, aplicar e acompanhar o estado das medidas, registar contactos com encarregados de educação, agendar reuniões, consultar históricos individuais consolidados e emitir resumos operacionais do turno.
- **Administrador do Sistema:** Responsável pela gestão de utilizadores e atribuição de perfis e permissões, bem como pelo registo e manutenção da estrutura académica base (turnos, cursos, classes e turmas).
- **Direção / Gestão Escolar:** Perfil de consulta para aceder a relatórios consolidados e indicadores globais da instituição (por exemplo, resumo estatístico de ocorrências por turma no final do trimestre letivo).
- **Professor / Funcionário:** Atua sobretudo como interveniente ou testemunha nas ocorrências escolares registadas; pode dispor de acesso restrito de consulta para acompanhar alunos sob a sua responsabilidade pedagógica.
- **Encarregado de Educação (Ator / Entidade Registada):** Encontra-se associado aos respetivos educandos no sistema. O coordenador regista os contactos realizados e as reuniões agendadas com esta entidade (a criação de um portal Web exclusivo para encarregados fica prevista para versões futuras).
