# Requisitos do Sistema — Caderneta Digital do Coordenador de Turno

## 1. Visão Geral

Aplicação web responsiva destinada a apoiar os coordenadores de turno de uma instituição de ensino médio técnico-profissional (industrial) na gestão centralizada de turmas, alunos, encarregados de educação, ocorrências disciplinares, medidas aplicadas, contactos, reuniões e relatórios de acompanhamento.

---

## 2. Requisitos de Utilizador (RU)

Os requisitos de utilizador descrevem, em linguagem acessível ao cliente, os serviços que a plataforma deve disponibilizar. Os itens marcados com **[MVP]** constituem o **produto mínimo obrigatório**.

* **RU01 — Autenticação e Controlo de Acesso [MVP]:** O utilizador deve conseguir iniciar sessão com identificador e palavra-passe, acedendo apenas às funcionalidades e aos dados permitidos ao seu perfil.

* **RU02 — Gestão de Utilizadores e Permissões:** A Direção deve conseguir criar, editar, ativar ou desativar contas e atribuir perfis de acesso aos membros da instituição.

* **RU03 — Gestão Académica Base (Turnos, Cursos, Classes e Turmas) [MVP]:** O utilizador autorizado deve conseguir registar, consultar e atualizar turnos, cursos técnicos, classes e turmas.

* **RU04 — Gestão de Alunos [MVP]:** O coordenador de turno deve conseguir registar, atualizar, pesquisar e consultar os dados dos alunos e a respetiva associação à turma.

* **RU05 — Gestão de Encarregados de Educação:** O coordenador de turno deve conseguir registar encarregados de educação com os respectivos contactos e associá-los a um ou mais alunos.

* **RU06 — Registo de Ocorrências Escolares [MVP]:** O coordenador de turno deve conseguir registar ocorrências escolares com data, hora, turno, local, tipo, gravidade e descrição detalhada, associando um ou vários alunos (mesmo de turmas distintas).

* **RU07 — Registo de Testemunhas e Intervenientes:** O coordenador de turno deve conseguir associar testemunhas e outros intervenientes (professores, funcionários ou terceiros) a uma ocorrência.

* **RU08 — Aplicação e Acompanhamento de Medidas [MVP]:** O coordenador de turno deve conseguir registar as medidas e decisões aplicadas a cada aluno numa ocorrência e acompanhar a evolução do seu cumprimento.

* **RU09 — Contactos, Reuniões e Lembretes:** O coordenador de turno deve conseguir registar contactos efetuados com encarregados, agendar reuniões de acompanhamento (registando a presença e a ata/resumo) e visualizar lembretes de medidas ou reuniões pendentes.

* **RU10 — Histórico Individual do Aluno [MVP]:** O coordenador de turno deve conseguir consultar o histórico cronológico completo de um aluno (turma atual, ocorrências, medidas aplicadas e respetivo estado, contactos e reuniões).

* **RU11 — Relatórios e Indicadores:** O coordenador de turno e a Direção devem conseguir filtrar ocorrências por período/trimestre, turma, curso ou turno e gerar resumos estatísticos de acompanhamento.

---

## 3. Requisitos Funcionais do Sistema (RF)

*(Redigidos segundo o padrão do Lab #03: «O sistema deve permitir que <ator/perfil> <faça o quê>.»)*

* **RF01 — Autenticação e Gestão de Contas [MVP]:** O sistema deve permitir que cada utilizador inicie e termine sessão de forma segura, acedendo apenas às rotas e operações autorizadas para o seu perfil, e que a Direção (perfil com privilégios de administração) registe, edite e desative contas de utilizador e atribua perfis de acesso (`Direção`, `Coordenador de Turno` e `Professor/Funcionário`).

* **RF02 — Gestão da Estrutura Académica [MVP]:** O sistema deve permitir que a Direção (e o coordenador de turno, quando autorizado) registe, consulte, edite e desative turnos, cursos, classes e turmas (identificadas por código/nome, ano letivo, turno, curso e classe).

* **RF03 — Gestão de Alunos [MVP]:** O sistema deve permitir que o coordenador de turno (ou a Direção) registe, pesquise, consulte e atualize alunos (número de processo, nome, turma atual e estado), impedindo a duplicação do número de processo.

* **RF04 — Gestão de Encarregados de Educação:** O sistema deve permitir que o coordenador de turno registe e atualize encarregados de educação (nome, telefone, e-mail, morada) e os associe numa relação muitos-para-muitos (N:M) aos respetivos alunos, indicando o grau de parentesco.

* **RF05 — Registo de Ocorrências com Múltiplos Alunos [MVP]:** O sistema deve permitir que o coordenador de turno registe uma ocorrência escolar (data/hora, turno, local, tipo, gravidade, descrição e autor do registo) e associe um ou vários alunos à mesma ocorrência em relação muitos-para-muitos (N:M), independentemente de pertencerem a turmas diferentes.

* **RF06 — Registo de Testemunhas e Intervenientes:** O sistema deve permitir que o coordenador de turno associe uma ou mais testemunhas ou intervenientes a uma ocorrência, indicando nome, tipo (Professor, Funcionário ou Outro) e papel na ocorrência.

* **RF07 — Aplicação e Acompanhamento de Medidas [MVP]:** O sistema deve permitir que o coordenador de turno registe medidas aplicadas a um ou mais alunos no âmbito de uma ocorrência (tipo de medida, descrição, data de aplicação, prazo previsto e data de conclusão), atualizando o seu estado entre os valores fixos: `Pendente`, `Em cumprimento`, `Cumprida` ou `Não cumprida`.

* **RF08 — Registo de Contactos e Agendamento de Reuniões:** O sistema deve permitir que o coordenador de turno registe contactos com encarregados de educação (data/hora, canal, resumo) e agende reuniões de acompanhamento (associadas ao aluno, encarregado e, opcionalmente, à ocorrência), registando a presença e a síntese do que foi tratado.

* **RF09 — Lembretes e Notificações Internas:** O sistema deve permitir que o coordenador de turno visualize no painel principal alertas e lembretes de medidas com prazo vencido ou pendente e de reuniões agendadas próximas.

* **RF10 — Consulta do Histórico Individual do Aluno [MVP]:** O sistema deve permitir que o coordenador de turno (e o professor, para alunos das suas turmas) pesquise um aluno e consulte o seu histórico cronológico consolidado de ocorrências, medidas aplicadas (com estado de cumprimento), contactos e reuniões, com filtros por data e tipo.

* **RF11 — Relatórios e Indicadores por Período:** O sistema deve permitir que o coordenador de turno e a Direção filtrem ocorrências por intervalo de datas/trimestre, turno, curso ou turma e consultem ou exportem resumos quantitativos (ex.: total de ocorrências por turma e estado das medidas).

---

## 4. Regras de Negócio (RN)

As regras de negócio representam normas próprias da instituição escolar, independentes da implementação técnica:

* **RN01 — Vínculo Académico do Aluno:** Cada aluno ativo deve estar matriculado numa turma ativa, a qual pertence obrigatoriamente a um turno, curso e classe.

* **RN02 — Participantes da Ocorrência:** Toda a ocorrência registada deve estar associada a, pelo menos, um aluno, podendo envolver vários alunos de turmas ou cursos distintos no mesmo turno.

* **RN03 — Vínculo da Medida Aplicada:** Uma medida disciplinar deve estar sempre associada a uma ocorrência previamente registada e a um aluno envolvido nessa ocorrência.

* **RN04 — Ciclo de Estado da Medida:** Toda a medida é criada com o estado inicial `Pendente` (ou `Em cumprimento`) e só pode ser marcada como `Cumprida` ou `Não cumprida` após avaliação do coordenador, com registo da data de atualização.

* **RN05 — Associação de Encarregados:** Um encarregado de educação pode ser responsável por mais do que um aluno, e um aluno pode ter mais do que um encarregado associado.

---

## 5. Requisitos Não Funcionais (RNF)

Classificados segundo as três famílias propostas por **Ian Sommerville** (*De Produto*, *Organizacionais* e *Externos*), com critérios verificáveis:

### 5.1 Requisitos de Produto (Usabilidade, Acessibilidade, Desempenho e Segurança)

* **RNF01 — Responsividade (Usabilidade):** A interface web deve adaptar-se automaticamente a ecrãs de computador e telemóvel, mantendo formulários e tabelas legíveis sem scroll horizontal indesejado.  
  *Fonte:* Lab #02 (Secção 5) e Nielsen (Heurística 8).

* **RNF02 — Clareza de Formulários e Prevenção de Erros (Usabilidade):** Todos os campos de formulário devem possuir etiquetas (`<label>`) explícitas e visíveis, indicar os campos obrigatórios e apresentar mensagens de erro claras que expliquem ao utilizador como corrigir dados inválidos antes ou durante a submissão.  
  *Fonte:* Lab #02 (Secção 5) e Nielsen (Heurísticas 5 e 9).

* **RNF03 — Tempo de Aprendizagem (Usabilidade):** Um coordenador de turno deve conseguir registar uma ocorrência escolar simples em menos de 3 minutos na primeira utilização, sem necessidade de formação técnica prévia.  
  *Fonte:* Sommerville (10.ª ed., Cap. 4 — Métricas de Usabilidade).

* **RNF04 — Contraste Visual Mínimo (Acessibilidade):** O texto e os elementos interativos da interface devem cumprir um rácio de contraste mínimo de 4,5:1 em relação ao fundo.  
  *Fonte:* WCAG 2.2 (Critério 1.4.3 — Contraste Mínimo) e Lab #02 (Secção 5).

* **RNF05 — Navegação Integral por Teclado (Acessibilidade):** Todas as funcionalidades, menus, ligações e botões do sistema devem ser navegáveis e acionáveis exclusivamente através do teclado (`Tab`, `Shift+Tab`, `Enter`), com foco visível.  
  *Fonte:* WCAG 2.2 (Diretriz 2.1 — Acessível por Teclado) e Lab #02 (Secção 5).

* **RNF06 — Texto Alternativo em Imagens (Acessibilidade):** Todas as imagens e ícones que transmitam informação funcional ou de estado devem incluir texto alternativo (`alt`) descritivo.  
  *Fonte:* WCAG 2.2 (Critério 1.1.1 — Conteúdo Não Textual) e Lab #02 (Secção 5).

* **RNF07 — Tempo de Resposta (Desempenho):** Em condições normais de rede, o carregamento das páginas e a consulta do histórico individual de um aluno devem ser concluídos em menos de 3 segundos.  
  *Fonte:* Sommerville (10.ª ed., Cap. 4 — Métricas de Desempenho).

* **RNF08 — Persistência Relacional e Integridade (Confiabilidade):** Os dados do sistema devem ser guardados numa base de dados relacional PostgreSQL (alojada remotamente na Neon), garantindo integridade referencial por chaves estrangeiras e persistência após reinícios do servidor.  
  *Fonte:* Lab #02 (Secção 5 — «Guardar os dados»).

* **RNF09 — Armazenamento Seguro de Palavras-passe (Segurança):** Nenhuma palavra-passe pode ser guardada em texto simples; o sistema deve aplicar obrigatoriamente uma função de hash criptográfico com *salt* (ex.: PBKDF2, Scrypt ou Argon2/bcrypt) antes de gravar na base de dados.  
  *Fonte:* Lab #02 (Secção 5 — «Segurança mínima») e Sommerville (Cap. 4).

* **RNF10 — Controlo de Acesso Baseado em Perfis no Servidor (Segurança):** Todas as rotas protegidas devem validar a sessão e o perfil do utilizador no servidor, bloqueando (HTTP 403) qualquer tentativa de visualização ou alteração fora das permissões do perfil.  
  *Fonte:* Lab #02 (Secção 5 — «Segurança mínima»).

### 5.2 Requisitos Organizacionais (Tecnologia e Processo)

* **RNF11 — Stack Tecnológica e Execução Local:** A aplicação deve ser desenvolvida em Python (framework Flask), com templates HTML5/Jinja2, Bootstrap 5 e base de dados PostgreSQL (Neon), executando localmente a partir das instruções do `README.md` sem credenciais expostas no código (uso de `.env` ignorado no `.gitignore`).  
  *Fonte:* Lab #02 (Secção 5) e decisão arquitetural da equipa.

* **RNF12 — Fluxo de Trabalho e Rastreabilidade no GitHub:** O desenvolvimento deve seguir Scrum com quadro Kanban no GitHub Projects, utilizando branches por *issue*, *Pull Requests* com revisão obrigatória por outro membro e registo diário das sprints.  
  *Fonte:* Lab #02 (Secções 5 e 6).

### 5.3 Requisitos Externos (Legais)

* **RNF13 — Proteção de Dados Pessoais e Dados Fictícios:** Todos os dados de alunos, encarregados de educação e funcionários usados nos testes, demonstrações e publicação devem ser estritamente fictícios, em conformidade com a legislação angolana de proteção de dados pessoais.  
  *Fonte:* Lei n.º 22/11, de 17 de junho (Angola) e Lab #02 (Secção 6).

---

## 6. Atores e Entidades do Domínio

*(Distinção alinhada com o Lab #03: apenas quem interage diretamente com o sistema é ator no diagrama de casos de uso).*

### 6.1 Atores do Sistema (Utilizadores com acesso direto)

* **Direção (Ator / Perfil de Administração Máxima):** Por ser a entidade hierárquica máxima da instituição («acima de todos»), assume diretamente os privilégios de administração do sistema. É responsável pela gestão de utilizadores e atribuição de perfis, configuração da estrutura académica base (turnos, cursos, classes e turmas) e consulta de relatórios consolidados e indicadores globais de todos os turnos.

* **Coordenador de Turno (Ator Principal / Núcleo do MVP):** Responsável pela gestão operacional do seu turno: registar e consultar alunos, registar ocorrências disciplinares, associar testemunhas e intervenientes, aplicar e acompanhar o cumprimento de medidas, registar contactos com encarregados, agendar reuniões e consultar o histórico consolidado dos estudantes.

* **Professor / Funcionário (Ator Secundário / Acesso Restrito):** Atua como testemunha ou interveniente nas ocorrências e pode consultar o histórico e acompanhamento dos alunos das suas turmas (com permissão de leitura).

### 6.2 Entidades do Domínio sem acesso direto ao Sistema *(Não são atores no Diagrama de Casos de Uso)*

* **Aluno:** Objeto central dos registos (matrícula, ocorrências, medidas, histórico); não acede diretamente à plataforma.

* **Encarregado de Educação:** Contacto e participante registado pelo coordenador nos atendimentos e reuniões; não possui acesso direto nesta versão.

* **Testemunha / Interveniente (sem conta de acesso):** Pessoa associada pelo coordenador a uma ocorrência para registo de factos (ex.: funcionário auxiliar ou terceiro que não interage diretamente com o sistema).

---

## 7. Priorização do Backlog (Para o MVP em relação às Sprints seguintes)

Para cumprir a **Atividade 10** do Lab #02, as funcionalidades foram ordenadas em três níveis de prioridade:

1. **Prioridade 1 — Produto Mínimo Obrigatório (Sprints 1 a 4):**
   * `RF01` (Autenticação e perfis), `RF02` (Turnos, cursos, classes e turmas), `RF03` (Alunos), `RF05` (Ocorrências com múltiplos alunos), `RF07` (Medidas aplicadas e estados) e `RF10` (Histórico individual do aluno).
   * *Justificação:* Respondem diretamente aos cinco módulos obrigatórios definidos no enunciado (Secção 4 — «Produto mínimo obrigatório»).

2. **Prioridade 2 — Funcionalidades Complementares de Alto Valor (Sprint 4/5, conforme tempo disponível):**
   * `RF06` (Testemunhas e intervenientes — essencial para o Cenário 1), `RF04` (Encarregados de educação), `RF08` (Contactos e reuniões — Cenário 2) e `RF11` (Relatório trimestral por turma — Cenário 3).
   * *Justificação:* Completam os três cenários reais descritos pelo coordenador de turno.

3. **Prioridade 3 — Funcionalidades Simplificadas ou Excluídas desta Versão:**
   * **Notificações externas por SMS/WhatsApp/e-mail (extensão do `RF09`):** Optou-se por **limitar esta funcionalidade a lembretes visuais internos no painel** (alertas de medidas pendentes e reuniões próximas), **ficando excluído o envio automático externo de SMS ou e-mail** nesta fase por exigir integração com serviços externos de terceiros que não acrescentam valor essencial ao MVP dentro do prazo de 20 dias.
   * **Portal exclusivo para Encarregados de Educação:** Excluído da versão atual por não fazer parte dos pedidos iniciais do coordenador e por aumentar os riscos de exposição de dados (Lei n.º 22/11).
  
 ---
 
## 8. Histórias de Utilizador e Critérios de Aceitação

### Prioridade 1 — Produto Mínimo Obrigatório (MVP)

* **HU01 — Autenticação e Acesso por Perfil (`RF01`, `RNF09`, `RNF10`)**
  Como **utilizador registado (Direção, Coordenador de Turno ou Professor/Funcionário)**, quero **iniciar e terminar sessão com credenciais seguras**, para **aceder apenas às funcionalidades e dados permitidos ao meu perfil**.
  * **Critérios de Aceitação:**
    * Dado que tenho uma conta ativa e insiro credenciais válidas, o sistema autentica-me e redireciona para o painel correspondente ao meu perfil.
    * Dado que insiro palavra-passe inválida ou estou sem sessão iniciada, o sistema bloqueia o acesso e apresenta mensagem clara sem expor dados sensíveis.
    * Dado que tento aceder a uma rota fora do meu perfil, o sistema bloqueia a operação no servidor (`HTTP 403`).

* **HU02 — Gestão da Estrutura Académica (`RF02`, `RN01`)**
  Como **Direção**, quero **registar, consultar, editar e desativar turnos, cursos, classes e turmas**, para **manter a organização académica da instituição atualizada**.
  * **Critérios de Aceitação:**
    * Dado que registo uma turma com turno, curso, classe e ano letivo válidos, a turma fica disponível para matrícula de alunos.
    * Dado que existem registos académicos inválidos ou incompletos, o sistema impede a gravação e indica os campos em falta.

* **HU03 — Gestão de Alunos (`RF03`, `RN01`, `RNF13`)**
  Como **Coordenador de Turno**, quero **registar, pesquisar, consultar e atualizar alunos associados a uma turma**, para **manter o cadastro dos estudantes organizado e sem duplicações**.
  * **Critérios de Aceitação:**
    * Dado que cadastro um aluno com número de processo único e turma válida, o registo é guardado e aparece nas listagens/pesquisas.
    * Dado que tento registar um número de processo já existente, o sistema bloqueia a duplicação e informa o utilizador.

* **HU04 — Registo de Ocorrências com Múltiplos Alunos (`RF05`, `RN02`, `RNF03`)**
  Como **Coordenador de Turno**, quero **registar uma ocorrência escolar e associar um ou vários alunos (mesmo de turmas diferentes)**, para **documentar incidentes disciplinares de forma centralizada**.
  * **Critérios de Aceitação:**
    * Dado que preencho os dados obrigatórios da ocorrência e seleciono um ou mais alunos, a ocorrência é gravada e fica vinculada a todos os alunos indicados.
    * Dado que não associo nenhum aluno à ocorrência, o sistema não permite concluir o registo.

* **HU05 — Aplicação e Acompanhamento de Medidas (`RF07`, `RN03`, `RN04`)**
  Como **Coordenador de Turno**, quero **registar medidas aplicadas a alunos numa ocorrência e atualizar o respetivo estado**, para **acompanhar o cumprimento das decisões disciplinares**.
  * **Critérios de Aceitação:**
    * Dado que associo uma medida a um aluno envolvido numa ocorrência, ela inicia no estado *Pendente* ou *Em cumprimento*.
    * Dado que o coordenador avalia a medida e altera o estado para *Cumprida* ou *Não cumprida*, o sistema guarda a alteração e a data de atualização.

* **HU06 — Consulta do Histórico Individual do Aluno (`RF10`, `RNF07`)**
  Como **Coordenador de Turno**, quero **consultar o histórico cronológico de um aluno com ocorrências, medidas e respetivos estados**, para **ter uma visão completa do percurso disciplinar do estudante**.
  * **Critérios de Aceitação:**
    * Dado que pesquiso e seleciono um aluno existente, o sistema apresenta os registos associados ordenados cronologicamente de forma rápida.
    * Dado que o aluno ainda não possui ocorrências ou medidas, o sistema exibe uma mensagem clara indicando que não há registos.

### Prioridade 2 — Funcionalidades Complementares

* **HU07 — Testemunhas e Intervenientes (`RF06`, `RN02`)**
  Como **Coordenador de Turno**, quero **associar testemunhas ou intervenientes a uma ocorrência**, para **registar quem presenciou ou participou no episódio**.
  * **Critérios de Aceitação:**
    * Dado que adiciono uma ou mais testemunhas/intervenientes com nome e tipo, esses dados ficam associados à ocorrência consultada.

* **HU08 — Encarregados de Educação, Contactos e Reuniões (`RF04`, `RF08`, `RN05`)**
  Como **Coordenador de Turno**, quero **associar encarregados de educação aos alunos e registar contactos e reuniões de acompanhamento**, para **manter o rastreio da comunicação com as famílias**.
  * **Critérios de Aceitação:**
    * Dado que associo um encarregado a um ou mais alunos e registo um contacto ou reunião, o histórico passa a refletir o atendimento realizado.

* **HU09 — Relatórios e Indicadores por Período (`RF11`)**
  Como **Coordenador de Turno ou Direção**, quero **filtrar ocorrências por período, turma, curso ou turno e ver resumos quantitativos**, para **apoiar decisões e relatórios trimestrais**.
  * **Critérios de Aceitação:**
    * Dado que aplico filtros de período e/ou turma/curso/turno, o sistema apresenta os totais correspondentes de forma legível.
