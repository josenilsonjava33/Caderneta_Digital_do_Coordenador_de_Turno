# Processo da Equipa — Caderneta Digital do Coordenador de Turno

## Valores do grupo (Atividade 1)

| Valor do Manifesto Ágil | Decisão do grupo na Caderneta Digital | O que continua a ter valor no lado direito |
| :--- | :--- | :--- |
| **Indivíduos e interações** mais que processos e ferramentas | Manter comunicação diária curta entre os 4 membros e alinhar dúvidas sobre os pedidos do coordenador de turno diretamente na equipa ou no canal combinado, usando o GitHub e o Kanban como apoio. | Processos e ferramentas continuam necessários para dar visibilidade ao trabalho, registar eventos no próprio dia e manter o histórico no GitHub. |
| **Software a funcionar** mais que documentação abrangente | Priorizar a entrega incremental dos 5 módulos do produto mínimo obrigatório a funcionar localmente (e com dados fictícios), mantendo a documentação objetiva e útil em vez de textos longos sem prática. | Documentação continua indispensável (como `processo.md`, registos das sprints, requisitos, casos de uso e `README`) para alinhar a equipa e suportar a avaliação e a defesa. |
| **Colaboração com o cliente** mais que negociação de contratos | Validar as entregas de cada Sprint com foco nas necessidades reais do coordenador de turno (cenários de ocorrências com vários alunos, acompanhamento de medidas e consulta de histórico). | Escopo, regras do laboratório e acordos do grupo continuam a orientar o que é obrigatório entregar e o que fica para versões seguintes. |
| **Responder a mudanças** mais que seguir um plano | Reavaliar prioridades e ajustar o plano nas revisões e retrospetivas de cada Sprint conforme o ritmo real da equipa e o retorno obtido. | O planeamento de cada Sprint e o objetivo do produto continuam a dar direção para evitar improviso sem rumo. |

Dar mais importância a **«software a funcionar»** do que a **«documentação abrangente»** não significa **«em vez de»** documentação: o grupo precisa de um produto funcional que cumpra os requisitos e o produto mínimo, mas também de documentação clara e atualizada (como o `README` com instruções de execução local, o `processo.md` e os registos das sprints) para que o trabalho seja compreendido, testado e avaliado.

## Equipa - Actividade 2
* *## Equipa

Fonte: The Scrum Guide 2020, secção «Scrum Team».

| Membro | Responsabilidade | Tarefas no projecto da Caderneta Digital |
|---|---|---|
| Luciano | Product Owner | Escreve e ordena a Lista do produto (issues com história de utilizador e critérios de aceitação); define o Objectivo do Produto; decide o que entra no produto mínimo; fala com o coordenador de turno e recolhe o seu retorno; aceita ou não os itens na revisão da sprint; representa o coordenador de turno quando não há retorno. |
| Josenilson | Scrum Master (e Developer) | Criou e mantém o repositório e o quadro Kanban; garante que os eventos acontecem e ficam registados no próprio dia; ajuda a remover impedimentos (acessos, convites, conflitos no Git); lembra a equipa das regras do processo.md e do quadro. |
| Emerson | Developer | Planeia o trabalho da sprint com a equipa; desenvolve as issues em ramos próprios; regista os eventos no ficheiro da sprint; revê pedidos de integração dos colegas; cumpre a Definição de Pronto. |
| Domingas | Developer | Planeia o trabalho da sprint com a equipa; desenvolve as issues em ramos próprios; mantém as regras do quadro e move os seus itens no próprio dia; revê pedidos de integração dos colegas; cumpre a Definição de Pronto. |

**Responsabilidades e não papéis.** O Scrum Guide 2020 fala em *responsabilidades* (accountabilities) e já não em papéis. Um papel é como um cargo, com uma pessoa fechada numa função. Uma responsabilidade diz pelo que essa pessoa responde perante a equipa. Assim, a mesma pessoa pode ter uma responsabilidade e ajudar noutras tarefas. No nosso grupo, por exemplo, o Scrum Master também programa e revê código. O Guia de 2020 também deixou de falar em «Equipa de Desenvolvimento» e passou a falar numa única Equipa Scrum, sem subequipas nem hierarquias. Todos respondem em conjunto pelo incremento entregue em cada sprint, e não apenas «cada um pela sua parte».

## Eventos - Actividade 3
* *Secção a ser preenchida 

## Objectivo do Produto e Definição de Pronto - Actividade 4

* **Objectivo do Produto:** Disponibilizar uma aplicação web responsiva que centralize e digitalize o acompanhamento disciplinar e académico do coordenador de turno numa instituição de ensino médio industrial, permitindo gerir alunos, encarregados de educação, turmas, ocorrências escolares, medidas aplicadas, reuniões e histórico, com segurança por perfil e dados fictícios.
* **Objectivo da Sprint 1:** Estabelecer a organização inicial do trabalho no repositório e no quadro Kanban no GitHub, definir as bases do acordo de processo (`processo.md`) e estruturar o levantamento de requisitos, histórias de utilizador (destacando os 5 módulos do produto mínimo) e o diagrama de casos de uso.
* **Definição de Pronto:** Um item de trabalho só é considerado concluído quando: (1) foi desenvolvido numa *branch* própria a partir da `main`; (2) passou por *Pull Request* ligado à *issue* (`Closes #n`) com revisão de outro membro da equipa e *merge* na `main`; (3) atende aos critérios de aceitação definidos e usa apenas dados fictícios; (4) foi verificado quanto ao funcionamento esperado, à responsividade e aos pontos básicos de usabilidade e acessibilidade; e (5) foi movido para o estado correspondente no quadro Kanban.

**Compromisso dos artefactos e itens fora da Definição de Pronto:** No *The Scrum Guide 2020*, cada artefacto tem um compromisso para garantir transparência e foco: o **Product Backlog** tem o **Objetivo do Produto**, o **Sprint Backlog** tem o **Objetivo da Sprint** e o **Incremento** tem a **Definição de Pronto** (o padrão de qualidade exigido para o trabalho ser considerado utilizável). Se um item não cumprir a Definição de Pronto até ao fim da Sprint, ele **não** faz parte do Incremento dessa Sprint e não é dado como concluído: regressa ao *Product Backlog* para ser reavaliado e, se fizer sentido, replaneado numa Sprint seguinte.

## Regras do quadro - Actividade 5

Fontes: The Kanban Guide (2020); GitHub Docs, «Customizing the board layout».

### As três práticas do Kanban no nosso quadro

| Prática do Kanban | Como aparece no nosso quadro do GitHub Projects |
|---|---|
| 1. Definir e visualizar o fluxo de trabalho | Cada item é uma issue. As cinco colunas mostram as etapas do fluxo. O campo Sprint e as vistas «Lista do produto» e «Sprint actual» mostram o trabalho de todos. |
| 2. Gerir activamente os itens no fluxo | Limite de trabalho em curso na coluna «Em Curso»; cada membro só puxa um novo item quando terminar o anterior; os itens são movidos no próprio dia; na reunião diária vemos os itens parados há mais tempo. |
| 3. Melhorar o fluxo | No fim de cada sprint calculamos as medidas de fluxo (trabalho em curso, débito, idade dos itens e tempo de ciclo) e, na retrospectiva, alteramos estas regras se for preciso. |

### O nosso fluxo (colunas)

| Coluna | O que significa um item estar aqui | Regra para entrar |
|---|---|---|
| Product Backlog | Item identificado, ainda não escolhido para nenhuma sprint. | Issue com título claro; o Product Owner ordena por prioridade. |
| A Fazer | Item escolhido para a sprint actual, à espera de alguém o começar. | Escolhido no planeamento da sprint, com Sprint atribuída e critérios de aceitação. |
| Em Curso | Alguém está a trabalhar no item, no seu próprio ramo. | Tem responsável (Assignee) e ramo criado; respeita o limite da coluna. |
| Em Revisão | O trabalho está feito e há um pedido de integração à espera de revisão. | Pull request aberto, com revisor pedido e «Closes #n». |
| Concluído | Pedido aprovado por outro membro, juntado à main, e cumpre a Definição de Pronto. | Merge feito; a issue fecha automaticamente. |

O fluxo **começa** quando um item passa de «A Fazer» para «Em Curso» e **termina** quando chega a «Concluído». É entre estes dois pontos que medimos o tempo de ciclo.

### Limite de trabalho em curso

**Limite da coluna «Em Curso»: 4 itens (um por membro).** Somos quatro e cada um trabalha num item de cada vez. Com este limite, terminamos um item antes de começar outro, evitamos ter muitos itens meio feitos no fim de uma sprint de apenas 4 dias e vemos logo quando alguém está bloqueado. Se o limite for atingido, ninguém começa um item novo. Em vez disso, ajuda a rever ou a desbloquear um item em curso. Este limite será revisto na retrospectiva de cada sprint, com base nas medidas de fluxo. 

## Desafio a vigiar - Actividade 6
* *Secção a ser preenchida

## Como combinamos o Scrum e o Kanban - Actividade 7
* *Secção a ser preenchida

## Ferramentas - Actividade 7
* *Secção a ser preenchida 

## Regras de uso da IA - Actividade 8
* *Secção a ser preenchida 


