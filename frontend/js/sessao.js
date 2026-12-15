/* Gestão visual da barra de navegação e menu do utilizador com base na sessão real do servidor Flask */
(function () {
  var PERFIS = {
    direcao: ["Direcção Pedagógica", "Direcção", ["alunos", "turmas", "utilizadores", "ano", "relatorios", "mensagens"], ["registo", "historico"]],
    direccao: ["Direcção Pedagógica", "Direcção", ["alunos", "turmas", "utilizadores", "ano", "relatorios", "mensagens"], ["registo", "historico"]],
    coordenador: ["Coordenador de Turno", "Coordenador de turno", ["alunos", "ocorrencias", "medidas", "relatorios"], ["historico"]],
    professor_funcionario: ["Professor", "Professor / Funcionário", ["professor"], []],
    professor: ["Professor", "Professor", ["professor"], []],
    aluno: ["Aluno", "Aluno", ["aluno"], []]
  };
  var NOMES = { alunos: "Alunos", turmas: "Turmas", utilizadores: "Funcionários", ano: "Ano lectivo", relatorios: "Relatórios", mensagens: "Mensagens", ocorrencias: "Ocorrências", medidas: "Medidas", professor: "As minhas turmas", aluno: "A minha situação" };

  // Lê o perfil e nome reais injetados pelo Flask no HTML (<html data-perfil="..." data-nome="...">)
  var chave = document.documentElement.dataset.perfil || "direcao";
  var nomeReal = document.documentElement.dataset.nome;
  var p = PERFIS[chave] || PERFIS["coordenador"];
  var nomeExibido = nomeReal || p[0];

  var pagina = location.pathname.split("/").pop().replace(".html", "") || "alunos";
  var actual = pagina === "registo" || pagina === "historico" ? "alunos" : pagina;

  var navEl = $('nav[aria-label="Principal"]');
  if (navEl) {
    navEl.innerHTML = p[2].map(function (k) {
      return '<a href="/' + k + '.html"' + (k === actual ? ' aria-current="page"' : "") + ">" + NOMES[k] + "</a>";
    }).join("");
  }

  var topPill = $(".top .pill");
  if (!topPill) return;

  var menu = document.createElement("div");
  menu.className = "conta";
  menu.innerHTML = '<button type="button" class="pill" aria-expanded="false" aria-controls="conta-menu"><b aria-hidden="true"></b><span></span></button>' +
    '<div id="conta-menu" hidden><p></p>' +
    '<a class="item" href="/logout" data-sair>Terminar sessão</a></div>';
  topPill.replaceWith(menu);

  var botao = $("button.pill", menu), caixa = $("#conta-menu"), avatar = $("b", botao);
  $("span", botao).textContent = nomeExibido;
  $("p", caixa).textContent = p[1];

  var partes = nomeExibido.trim().split(" ");
  avatar.textContent = partes[0][0] + (partes.length > 1 ? partes[partes.length - 1][0] : "");

  function abrir(sim) { caixa.hidden = !sim; botao.setAttribute("aria-expanded", sim); }
  botao.addEventListener("click", function () { abrir(caixa.hidden); });
  document.addEventListener("click", function (e) { if (!menu.contains(e.target)) abrir(false); });
  menu.addEventListener("keydown", function (e) { if (e.key === "Escape") { abrir(false); botao.focus(); } });
})();