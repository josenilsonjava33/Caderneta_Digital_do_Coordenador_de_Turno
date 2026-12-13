/* Perfis (só demonstração no navegador; a segurança a sério precisa de servidor) */
(function () {
  var PERFIS = {
    direccao: ["Ana Sapalo", "Direcção", ["alunos", "turmas", "utilizadores", "ano", "relatorios", "mensagens"], ["registo", "historico"]],
    coordenador: ["Carlos Mbala", "Coordenador de turno", ["alunos", "ocorrencias", "medidas", "relatorios"], ["historico"]],
    professor: ["Teresa Quissanga", "Professor", ["professor"], []],
    aluno: ["Mateus Kiala Domingos", "Aluno", ["aluno"], []]
  };
  var NOMES = { alunos: "Alunos", turmas: "Turmas", utilizadores: "Funcionários", ano: "Ano lectivo", relatorios: "Relatórios", mensagens: "Mensagens", ocorrencias: "Ocorrências", medidas: "Medidas", professor: "As minhas turmas", aluno: "A minha situação" };
  var chave = sessionStorage.getItem("cd-perfil"), p = PERFIS[chave];
  var pagina = location.pathname.split("/").pop().replace(".html", "");
  if (!p) return location.replace("login.html");
  if (p[2].concat(p[3]).indexOf(pagina) < 0) return location.replace(p[2][0] + ".html");
  var escola = JSON.parse(localStorage.getItem("cd-escola") || "null");
  if (chave === "coordenador" && escola) {
    var id = Object.values(escola.anos[escola.ano].coord)[0];
    p[0] = "Coordenador por nomear";
    escola.func.forEach(function (f) { if (f.id === id) p[0] = f.nome; });
  }
  document.documentElement.dataset.perfil = chave;
  var actual = pagina === "registo" || pagina === "historico" ? "alunos" : pagina;
  $('nav[aria-label="Principal"]').innerHTML = p[2].map(function (k) {
    return '<a href="' + k + '.html"' + (k === actual ? ' aria-current="page"' : "") + ">" + NOMES[k] + "</a>";
  }).join("");

  var menu = document.createElement("div");
  menu.className = "conta";
  menu.innerHTML = '<button type="button" class="pill" aria-expanded="false" aria-controls="conta-menu"><b aria-hidden="true"></b><span></span></button>' +
    '<div id="conta-menu" hidden><p></p>' + (chave === "aluno" ? "" : '<label class="item">Mudar fotografia<input type="file" accept="image/*" class="vh"></label>') +
    (chave === "direccao" ? "" : '<button type="button" class="item" data-msg>Enviar mensagem à Direcção</button>') +
    '<a class="item" href="index.html" data-sair>Terminar sessão</a></div>';
  $(".top .pill").replaceWith(menu);
  var botao = $("button.pill", menu), caixa = $("#conta-menu"), avatar = $("b", botao);
  $("span", botao).textContent = p[0];
  $("p", caixa).textContent = p[1];
  function foto() {
    var f = chave === "aluno" ? null : localStorage.getItem("cd-foto-" + chave);
    avatar.style.backgroundImage = f ? "url(" + f + ")" : "";
    avatar.textContent = f ? "" : p[0].split(" ")[0][0] + p[0].split(" ").pop()[0];
  }
  foto();
  function abrir(sim) { caixa.hidden = !sim; botao.setAttribute("aria-expanded", sim); }
  botao.addEventListener("click", function () { abrir(caixa.hidden); });
  document.addEventListener("click", function (e) { if (!menu.contains(e.target)) abrir(false); });
  menu.addEventListener("keydown", function (e) { if (e.key === "Escape") { abrir(false); botao.focus(); } });
  $("[data-sair]", menu).addEventListener("click", function () { sessionStorage.removeItem("cd-perfil"); });
  if ($("input", menu)) $("input", menu).addEventListener("change", function () {
    var img = new Image();
    img.onload = function () {
      var c = document.createElement("canvas"), l = Math.min(img.width, img.height);
      c.width = c.height = 96;
      c.getContext("2d").drawImage(img, (img.width - l) / 2, (img.height - l) / 2, l, l, 0, 0, 96, 96);
      try { localStorage.setItem("cd-foto-" + chave, c.toDataURL("image/jpeg")); } catch (e) {}
      foto();
    };
    if (this.files[0]) img.src = URL.createObjectURL(this.files[0]);
  });

  var escrever = $("[data-msg]", menu);
  if (!escrever) return;
  var d = document.createElement("dialog");
  d.setAttribute("aria-labelledby", "t-msg");
  d.innerHTML = '<form method="dialog"><h2 id="t-msg">Mensagem à Direcção</h2><div class="field"><label for="msg">Mensagem</label><textarea id="msg" rows="4" required></textarea></div>' +
    '<div class="actions"><button class="btn" value="enviar">Enviar</button><button class="btn sec" value="" formnovalidate>Cancelar</button></div></form>';
  document.body.appendChild(d);
  escrever.addEventListener("click", function () { abrir(false); d.returnValue = ""; d.showModal(); });
  d.addEventListener("close", function () {
    var t = $("#msg"), texto = t.value.trim();
    if (d.returnValue !== "enviar" || !texto) return;
    var lista = JSON.parse(localStorage.getItem("cd-mensagens") || "[]");
    lista.unshift({ de: p[0], perfil: p[1], texto: texto, data: new Date().toLocaleString("pt-PT") });
    localStorage.setItem("cd-mensagens", JSON.stringify(lista));
    t.value = "";
    var ok = document.createElement("div");
    ok.className = "alert ok";
    ok.setAttribute("role", "status");
    ok.textContent = "Mensagem enviada à Direcção.";
    $("main").prepend(ok);
  });
})();
