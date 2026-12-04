# Acordo de Processo da Equipa

* **Projeto:** Caderneta Digital do Coordenador de Turno
* **Unidade Curricular:** Engenharia de Software I
* **Instituição:** Instituto Superior Politécnico de Tecnologias e Ciências (ISPTEC)
* **Turma:** EIN5-M1
* **Período:** 2 de dezembro a 21 de dezembro de 2026

---

## 1. Valores da Equipa (Manifesto Ágil)

Com base nos princípios do Manifesto Ágil, assumimos os seguintes compromissos práticos para o desenvolvimento do projeto:

| Valor Ágil | Aplicação prática na equipa | O que continua a ser importante |
| :--- | :--- | :--- |
| **Indivíduos e interações** mais do que processos e ferramentas | Alinhamos dúvidas e decisões técnicas diariamente no WhatsApp antes de começar a programar. | O uso do Git e do GitHub Projects mantém-se obrigatório para rastreabilidade. |
| **Software a funcionar** mais do que documentação exaustiva | Priorizamos módulos funcionais e testáveis (como o registo de ocorrências) em vez de documentação longa e teórica. | O modelo da base de dados, os casos de uso e o README continuam a ser mantidos atualizados. |
| **Colaboração com o cliente** mais do que negociação de contratos | O Product Owner valida os ecrãs e os fluxos de cada entrega com o coordenador de turno ao longo do projeto. | Os requisitos definidos no enunciado servem como base formal do que precisa de ser entregue. |
| **Responder à mudança** mais do que seguir um plano | Se identificarmos a necessidade de novos campos ou ajustes na base de dados durante o desenvolvimento, adaptamos na sprint seguinte. | O calendário das 5 sprints e o prazo final de entrega mantêm-se fixos. |

Dar prioridade ao que está à esquerda não significa ignorar documentação, ferramentas ou planeamento. Significa apenas evitar burocracia desnecessária e focar no que gera valor funcional primeiro.

---

## 2. Estrutura e Responsabilidades da Equipa

Seguindo o Guia do Scrum (2020), não existem hierarquias dentro da equipa. Trabalhamos como uma única Scrum Team, com responsabilidades definidas:

* **Product Owner:** Luciano Eduardo  
  Gere e prioriza o Product Backlog, representa as necessidades do coordenador de turno e valida se as funcionalidades implementadas cumprem os critérios esperados.

* **Scrum Master:** Josenilson António  
  Acompanha o cumprimento das práticas Scrum e Kanban, garante a atualização do quadro no GitHub Projects, ajuda a resolver bloqueios e facilita as reuniões.

* **Developers:** Emerson Lourenço, Domingas Neto, Luciano Eduardo e Josenilson António  
  Toda a equipa participa na modelação da base de dados, desenvolvimento da interface e da lógica de servidor, bem como nos testes e revisões de código.

**Porquê falar em "responsabilidades" e não em "papéis"?**  
O termo "papel" sugere cargos isolados, levando à ideia de que quem gere o produto ou o processo não participa na parte técnica. Assumir "responsabilidades" garante colaboração total: mesmo com PO e SM definidos, todos contribuem diretamente no código e nos testes.

---

## 3. Adaptação dos Eventos do Scrum

Como o projeto decorre em sprints curtas de 4 dias reais (simulando ciclos de 2 semanas), ajustámos a duração dos eventos à nossa carga horária:

| Evento | Objetivo | Participantes | Duração padrão (1 mês) | Nossa adaptação (4 dias) | Resultado esperado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Sprint** | Ciclo fixo para desenvolver e integrar funcionalidades prontas. | Toda a equipa | Até 1 mês | **4 dias reais** | Incremento funcional da aplicação. |
| **Sprint Planning** | Definir o objetivo da sprint e selecionar as tarefas do backlog. | Toda a equipa | Até 8 horas | **30 minutos** (Dia 1) | Objetivo definido e tarefas atribuídas. |
| **Daily Scrum** | Alinhamento diário sobre progresso e eventuais bloqueios. | Developers | 15 minutos | **Registo escrito diário** (3 linhas por membro) | Visibilidade diária e deteção rápida de impedimentos. |
| **Sprint Review** | Demonstrar as funcionalidades concluídas e recolher feedback. | Equipa e Coordenador | Até 4 horas | **20 minutos** (Dia 4) | Validação da entrega e ajustes para a sprint seguinte. |
| **Sprint Retrospective** | Avaliar o funcionamento da equipa e definir melhorias no processo. | Toda a equipa | Até 3 horas | **15 minutos** (após a Review) | Ação prática de melhoria para a próxima sprint. |

**Justificação da Daily escrita:** Devido a horários de aulas diferentes e outras disciplinas em paralelo, reunir todos à mesma hora todos os dias seria inviável. O registo diário no ficheiro da sprint (`o que fiz`, `o que vou fazer` e `impedimentos`) mantém a equipa alinhada e deixa histórico com data e hora no repositório.

---

## 4. Objetivo do Produto e Definição de Pronto

* **Objetivo do Produto (Product Goal):**  
  Entregar uma aplicação web simples, segura e responsiva que permita aos coordenadores de turno gerir turmas, consultar alunos e registar ocorrências disciplinares e medidas aplicadas num único sistema centralizado.

* **Definição de Pronto (Definition of Done):**  
  Uma tarefa só passa para *Concluído* quando cumpre todos os critérios abaixo:
  1. Cumpre os requisitos da issue e funciona localmente sem erros;
  2. Foi desenvolvida numa branch dedicada, submetida via Pull Request e aprovada por pelo menos outro colega;
  3. Utiliza apenas dados fictícios (cumprimento da Lei n.º 22/11 sobre proteção de dados);
  4. Foi integrada (merge) na branch `main`;
  5. A interface é responsiva, funcionando corretamente em computador e telemóvel.

---

## 5. Regras do Quadro Kanban (GitHub Projects)

O quadro está estruturado em 5 colunas para controlar o fluxo das tarefas:

1. **Product Backlog:** Lista de funcionalidades e requisitos ainda por iniciar.
2. **A Fazer (Todo):** Tarefas planeadas especificamente para a sprint em curso.
3. **Em Curso (In Progress):** Tarefas em desenvolvimento ativo.
   * *Limite de WIP (Work In Progress):* Máximo de **4 tarefas em simultâneo** (uma por membro), evitando acumular trabalho aberto sem concluir.
4. **Em Revisão (In Review):** Desenvolvimento concluído, a aguardar revisão e aprovação do Pull Request por um colega.
5. **Concluído (Done):** Tarefas que cumprem a Definição de Pronto e já estão integradas na `main`.

---

### Limite de trabalho em curso

**Limite da coluna «Em Curso»: 4 itens (um por membro).** Somos quatro e cada um trabalha num item de cada vez. Com este limite, terminamos um item antes de começar outro, evitamos ter muitos itens meio feitos no fim de uma sprint de apenas 4 dias e vemos logo quando alguém está bloqueado. Se o limite for atingido, ninguém começa um item novo. Em vez disso, ajuda a rever ou a desbloquear um item em curso. Este limite será revisto na retrospectiva de cada sprint, com base nas medidas de fluxo. 

## 6. Desafio a vigiar
Segundo a revisão sistemática de Ahmad, Markkula e Oivo (2013) sobre o Kanban no desenvolvimento de software, o método traz benefícios, mas também desafios.

**Dois benefícios relatados:**
1. **Melhor comunicação e coordenação na equipa.** Com o trabalho visível no quadro, todos percebem o que está a ser feito e por quem.
2. **Melhor qualidade do software.** Ao limitar o trabalho em curso, a equipa conclui cada item antes de começar outro, o que reduz erros.

**Dois desafios relatados:**
1. **Dificuldade em gerir o limite de trabalho em curso.**
2. **Falta de formação e experiência** com o método.

**Desafio que vamos vigiar: o limite de trabalho em curso.**
No nosso quadro, a coluna «Em Curso» tem um limite de 4 itens, mas o GitHub Projects não impede ninguém de ultrapassá-lo. Por isso, o cumprimento depende da disciplina da equipa. Num sprint de apenas 4 dias, acumular itens a meio pode deixar o sprint com trabalho por acabar.

**O que vamos fazer para reduzir este desafio:**
- Verificar, na reunião diária escrita, quantos itens estão em «Em Curso»;
- Quando o limite for atingido, ninguém começa um item novo e ajuda-se a rever ou a desbloquear um item já em curso;
- Registar na retrospectiva se o limite foi respeitado e ajustá-lo se for preciso.

Esta secção é revista em todas as retrospectivas.

*Fonte: Ahmad, M. O.; Markkula, J.; Oivo, M. Kanban in software development: A systematic literature review. 39th Euromicro Conference on Software Engineering and Advanced Applications (SEAA), IEEE, 2013.*

## 7. Como combinamos o Scrum e o Kanban
| Aspecto | Scrum | Kanban |
| :--- | :--- | :--- |
| **Ritmo das entregas** | Ciclos fixos (sprints), cada um a terminar num incremento. | Fluxo contínuo: os itens são entregues quando ficam prontos. |
| **Responsabilidades** | Três: Product Owner, Scrum Master e Developers. | Não define responsabilidades próprias. |
| **Mudanças a meio do ciclo** | O Objectivo da Sprint protege o ciclo; novas ideias vão para o Product Backlog. | Mudanças podem entrar a qualquer momento, respeitando o limite de trabalho em curso. |
| **Medidas** | Foca-se no Objectivo da Sprint e no incremento entregue. | Medidas de fluxo: trabalho em curso, débito, tempo de ciclo e idade dos itens. |

**O que vem do Scrum:** as sprints (2 a 5, 6 a 9, 10 a 13, 14 a 17 e 18 a 21 de Dezembro), as responsabilidades da equipa, os cinco eventos adaptados e os artefactos (Product Backlog, Objectivo da Sprint e Definição de Pronto).

**O que vem do Kanban:** o quadro visual no GitHub Projects com as colunas do nosso fluxo, o limite de 4 itens em «Em Curso» e as medidas de fluxo calculadas no fim de cada sprint.

**Como as medidas apoiam os eventos do Scrum:**
- **Reunião diária:** vemos quantos itens estão em «Em Curso» e se algum está parado há muito tempo.
- **Retrospectiva:** olhamos para o débito, o tempo de ciclo e a idade dos itens para decidir o que mudar na sprint seguinte, incluindo o limite de trabalho em curso.

O Kanban não altera o Scrum, apenas acrescenta uma forma de ver e melhorar o fluxo do trabalho.

*Fonte: The Scrum Guide (2020); The Kanban Guide for Scrum Teams (Scrum.org, 2021); The Kanban Guide (2020).*


## 7. Ferramentas
| Ferramenta | Para quê | Quem usa |
| :--- | :--- | :--- |
| **Git e GitHub** | Código, ramos, Pull Requests e revisões | Todos |
| **GitHub Projects** | Quadro Kanban, campo Sprint e vistas | Todos |
| **VS Code** | Edição de código e painel Git | Todos |
| **WhatsApp** | Comunicação diária e dúvidas ao coordenador | Todos |
| **Ferramenta de IA** | Apoio a explicações e revisão de texto, sempre verificada nas fontes | Todos |

## 8. Regras de uso da IA
Podemos usar IA como apoio, cumprindo três condições:

1. **Registar.** Anotamos o que foi gerado com apoio de IA e com que ferramenta, na tabela de registo abaixo e na declaração do relatório.
2. **Verificar e explicar.** Confirmamos nas fontes oficiais (Scrum Guide, Kanban Guide, GitHub Docs) tudo o que a IA gerar. Na defesa, cada membro explica sozinho o que entregou, seja código ou texto.
3. **Proteger os dados.** Nenhum dado pessoal real de alunos, encarregados de educação ou funcionários entra nas ferramentas de IA (Lei n.º 22/11, Lei da Protecção de Dados Pessoais). Usamos apenas dados fictícios.

