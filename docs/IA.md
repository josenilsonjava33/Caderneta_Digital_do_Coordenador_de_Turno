# Registo e Declaração do Uso de Inteligência Artificial

* **Projeto:** Caderneta Digital do Coordenador de Turno
* **Disciplina:** Engenharia de Software I (Lab #02) · ISPTEC · Turma EIN5-M1
* **Equipa:** Luciano Eduardo, Josenilson António, Emerson Lourenço e Domingas Antunes

---

## 1. Princípios e Regras Seguidas pelo Grupo

Em conformidade com as orientações da unidade curricular e a secção **«Regras de uso da IA»** do ficheiro `processo.md`, todas as interações com ferramentas de inteligência artificial respeitaram quatro regras obrigatórias:

1. **Verificação nas fontes oficiais:** Todo o conteúdo teórico e metodológico sugerido por IA foi validado diretamente no *Scrum Guide (2020)*, no *Kanban Guide*, no *Manifesto Ágil*, na documentação oficial do *Flask / SQLAlchemy / PostgreSQL* e nas normas *WCAG 2.2* e *10 Heurísticas de Nielsen*.
2. **Transparência e registo:** Todas as partes em que houve apoio de IA estão discriminadas na tabela da secção seguinte, indicando ferramenta, membro, finalidade e o que foi revisto ou alterado pela equipa.
3. **Domínio individual:** Nenhum código ou texto foi integrado na branch `main` sem leitura prévia, testes locais e revisão por pares em *Pull Request*, garantindo que cada membro consegue explicar o seu funcionamento.
4. **Proteção de Dados Pessoais (Lei n.º 22/11):** Nenhum dado pessoal real de alunos, encarregados ou professores foi introduzido em ferramentas de IA. Todos os nomes, e-mails, processos e ocorrências utilizados são estritamente fictícios.

---

## 2. Tabela de Registo de Uso da IA

| Data / Sprint | Membro | Ferramenta | Parte do Trabalho | Finalidade | O que foi verificado e ajustado pelo grupo |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Sprint 1** (3–5 dez) | Emerson Lourenço | Gemini | `processo.md` (Eventos) e `sprints/sprint-1.md` | Estruturar a tabela de adaptação dos 5 eventos do Scrum para sprints de 4 dias e rever a lista de RNF. | Verificado no *Scrum Guide 2020* (secção *Scrum Events*) e *WCAG 2.2*; linguagem ajustada ao estilo direto da equipa e removidas expressões genéricas. |
| **Sprint 1** (2–5 dez) | Luciano Eduardo | ChatGPT e Gemini | `docs/requisitos.md` e Atividade 8 | Apoio na organização dos requisitos e realização da experiência de verificação da IA sobre papéis/eventos do Scrum. | Comparada a resposta da IA com o *Scrum Guide 2020*, identificando termos desatualizados (como «papéis» em vez de «responsabilidades»). |
| **Sprint 2** (6–9 dez) | Domingas Antunes | ChatGPT e Gemini | `database/` (Esquema SQL inicial) | Apoio na escrita de scripts SQL em PostgreSQL e validação de chaves estrangeiras e restrições `CHECK`. | Removida a redundância entre `admin` e `direcao`, corrigida a aceitação de acentos no turno (`Manhã`/`Tarde`) e testada a execução na Neon. |
| **Sprint 2–4** (8–17 dez) | Emerson Lourenço | Gemini | Backend (`app.py`) e ligação aos templates HTML | Apoio na estruturação de rotas Flask, modelos SQLAlchemy (`Ocorrencia`, `Medida`, `ContactoEncarregado`, `Reuniao`) e integração Jinja2. | Removidos os scripts de simulação estática (`dados.js`, `escola.js`, `ecras.js`) que bloqueavam os formulários com `preventDefault()`; corrigida a comparação de datas com `tzinfo=None` e testados todos os perfis localmente. |
| **Sprint 3–5** (10–21 dez) | Josenilson António | ChatGPT e Claude | Interface (`frontend/`), acessibilidade e revisão visual | Apoio em ajustes de CSS responsivo, acessibilidade de formulários e validação semântica HTML. | Testado em ecrã de computador e telemóvel, garantindo contraste adequado e funcionamento por teclado (*Tab* / *Enter*). |
| **Sprint 5** (19–21 dez) | Luciano Eduardo | ChatGPT e Claude | `/relatorios`, `/ano` e revisão final de `app.py` | Apoio na construção das queries de agregação por trimestre/turma no SQLAlchemy. | Validados os filtros diretamente na base de dados Neon e confirmada a separação de acessos entre Coordenador e Direção. |
| **Revisão Final** (30 dez 2026 - 4 jan 2027) | Equipa | Gemini e Claude | `IA.md`, correção do turno do coordenador e publicação | Apoio na estruturação deste registo, diagnóstico do campo `turno` no registo de coordenadores e preparação para publicação online. | Todo o código sugerido foi revisto, testado localmente no VS Code e no ambiente de teste antes da integração na `main`. |

---

## 3. Verificação Crítica: Onde a IA Falhou ou Precisou de Correção Humana

Para além da Atividade 8 (registada na documentação de processo), durante o desenvolvimento prático a equipa identificou situações em que as sugestões iniciais da IA não podiam ser aceites diretamente e exigiram intervenção crítica:

1. **Conflito entre scripts JS do frontend e o servidor Flask:** Nas primeiras integrações, a IA manteve referências a ficheiros como `ecras.js` e `sessao.js` originais, o que causou bloqueios de submissão (`preventDefault()`) e redirecionamentos em ciclo infinito (`302` entre `/alunos.html` e `/login.html`). A equipa diagnosticou o conflito através dos logs HTTP do terminal e substituiu a leitura do `sessionStorage` pelos dados reais da sessão no Flask.
2. **Alinhamento de nomes e restrições SQL:** A primeira proposta de modelos ORM gerada para ocorrências usava nomes de colunas diferentes (`autor_id`, `data_hora`) dos definidos no script SQL da equipa (`registado_por_id`, `ocorrido_em`, `papel`), além de não prever o campo `ativo` para anulação lógica. A equipa reescreveu os modelos para espelhar fielmente o esquema PostgreSQL aprovado.
3. **Regra de negócio dos perfis escolares:** A IA sugeriu inicialmente um perfil separado de «Admin de TI» (`admin`) além da «Direção». Em análise de grupo com base no enunciado, a equipa corrigiu a modelação fundindo a administração na `direcao`, eliminando o perfil artificial.
4. **Controlo de ficheiros sensíveis (`.env`):** O grupo garantiu manualmente a exclusão do `.env` no `.gitignore` e a configuração das variáveis de ambiente no servidor, evitando expor credenciais da base de dados Neon.

---

## 4. Declaração de Autoria e Responsabilidade

Declaramos que a conceção da arquitetura, a gestão das Sprints e do quadro Kanban no GitHub Projects, os commits, as revisões de *Pull Requests* e o código final da **Caderneta Digital do Coordenador de Turno** são da responsabilidade da equipa. As ferramentas de inteligência artificial foram utilizadas estritamente como apoio técnico e redacional, sob supervisão e verificação contínua de todos os membros.