# Caderneta Digital: ecrãs (HTML estático)

Abra `index.html` no navegador (duplo clique). Não precisa de servidor nem de instalar nada.

| Ficheiro | Ecrã |
|---|---|
| `index.html` | Página inicial pública |
| `login.html` | Entrar |
| `alunos.html` | Listagem de alunos |
| `turmas.html` | Listagem de turmas |
| `registo.html` | Registar aluno |
| `css/base.css` | Cores (claro/escuro), reset, tipografia, acessibilidade |
| `css/componentes.css` | Cabeçalho, menu, botões, campos, alertas |
| `css/inicio.css` | Página inicial e login |
| `css/paginas-internas.css` | Alunos e turmas (filtros, tabelas) |
| `css/registo.css` | Registar aluno |
| `css/responsivo.css` | Telemóvel e tablet |
| `js/tema.js` | Botão de modo claro/escuro |
| `js/comum.js` | Funções dos formulários (erros) |
| `js/login.js`, `js/registo.js`, `js/alunos.js` | Comportamento de cada ecrã |

Os formulários só validam os campos; ainda não há ligação à base de dados. Todos os dados são fictícios (Lei n.º 22/11).

A fotografia da página inicial é `img/alunos.jpg` (formato horizontal 3:2, de preferência 1200 × 800).

## Ecrãs adicionados (só interface)

`ocorrencias.html`, `medidas.html`, `historico.html`, `relatorios.html` e `utilizadores.html`, com `css/ecras.css` e `js/ecras.js`. Sem gravação nem controlo de acesso por perfil.

## Perfis (demonstração)

`direccao@`, `coordenador@`, `professor@`, `aluno@escola.co.ao`, com qualquer palavra-passe de 8+ caracteres. O controlo por perfil é feito só no navegador (`js/sessao.js`) e não é segurança real.
