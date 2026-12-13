/* Ecrãs que só mostram dados: aluno, professor, histórico e mensagens */
(function () {
  function linhas(proc) {
    var s = situacoes[proc] || [];
    if (!s.length) return '<p class="note">Sem ocorrências registadas.</p>';
    return '<ol class="linha">' + s.map(function (o) {
      return "<li><b>" + o[0] + " · " + o[1] + '</b> <span class="badge ' + (o[2] === "Leve" ? "off" : "warn") + '">' + o[2] + "</span><p>Medida: " + o[3] + " (" + o[4].toLowerCase() + ").</p>" + (/direccao|coordenador/.test(document.documentElement.dataset.perfil) ? "<p>Registada por Carlos Mbala.</p>" : "") + "</li>";
    }).join("") + "</ol>";
  }
  function porCumprir(proc) {
    return (situacoes[proc] || []).filter(function (o) { return o[4] !== "Cumprida"; }).length;
  }
  if ($("#minha")) {
    var meu = "2026/0142", minhas = situacoes[meu] || [], falta = porCumprir(meu);
    $("#minha").innerHTML = linhas(meu);
    $("#a-total").textContent = minhas.length;
    $("#a-falta").textContent = falta;
    $("#a-feitas").textContent = minhas.length - falta;
    $("#a-fazer").innerHTML = minhas.filter(function (o) { return o[4] !== "Cumprida"; }).map(function (o) {
      return '<p class="tarefa"><b>' + o[3] + "</b><br>" + (o[5] ? "Até " + o[5] + " · " : "") + o[1] + " de " + o[0] + "</p>";
    }).join("") || '<p class="note">Não tem medidas por cumprir.</p>';
  }
  if ($("#lista-turmas")) {
    var escola = JSON.parse(localStorage.getItem("cd-escola") || "null");
    professor(escola ? escola.func.filter(function (f) { return f.id === 2; })[0].turmas.filter(function (c) { return !escola.turmas.some(function (t) { return t.cod === c && t.removida; }); }) : ["INF-10A-M", "INF-11A-M"]);
  }
  function professor(turmas) {
    var actual = turmas[0], corpo = $("main tbody");
    function dos(t) { return alunos.filter(function (a) { return a[2] === t && !a[5]; }); }
    var todos = [].concat.apply([], turmas.map(dos));
    $("#p-turmas").textContent = turmas.length;
    $("#p-alunos").textContent = todos.length;
    $("#p-falta").textContent = todos.filter(function (a) { return porCumprir(a[0]); }).length;
    function menu() {
      var q = $("#pt").value.toLowerCase().trim();
      $("#lista-turmas").innerHTML = "";
      turmas.filter(function (t) { return t.toLowerCase().indexOf(q) > -1; }).forEach(function (t) {
        var b = document.createElement("button");
        b.type = "button";
        b.textContent = t + " · " + dos(t).length + " alunos";
        b.setAttribute("aria-pressed", t === actual);
        b.addEventListener("click", function () { actual = t; menu(); tabela(); });
        $("#lista-turmas").appendChild(b);
      });
    }
    function tabela() {
      var q = $("#pa").value.toLowerCase().trim(), so = $("#pp").checked;
      $("#t-sel").textContent = actual || "Ainda sem turma";
      corpo.innerHTML = "";
      dos(actual).filter(function (a) {
        return (a[0] + " " + a[1]).toLowerCase().indexOf(q) > -1 && (!so || porCumprir(a[0]));
      }).forEach(function (a) {
        var n = porCumprir(a[0]), tr = document.createElement("tr");
        tr.innerHTML = '<td data-label="N.º de processo">' + a[0] + '</td><td data-label="Nome">' + a[1] + '</td><td data-label="Estado"><span class="badge ' + (n ? "warn" : "") + '">' + (n ? "Por cumprir" : "Sem pendências") + '</span></td><td data-label="Acções"><button type="button" class="btn sec sm">Ver situação</button></td>';
        $("button", tr).addEventListener("click", function () {
          $("#ver-nome").textContent = a[1];
          $("#ver-linha").innerHTML = linhas(a[0]);
          $("#ver").showModal();
        });
        corpo.appendChild(tr);
      });
      $("#p-vazio").hidden = corpo.children.length > 0;
    }
    $("#pt").addEventListener("input", menu);
    $("#pa").addEventListener("input", tabela);
    $("#pp").addEventListener("change", tabela);
    menu();
    tabela();
  }
  if ($("#h-linha")) {
    var proc = new URLSearchParams(location.search).get("p");
    var a = alunos.filter(function (x) { return x[0] === proc; })[0] || alunos[0];
    $("main h1").textContent = a[1];
    $("main .head p").textContent = "N.º " + a[0] + " · " + a[2];
    $("#h-linha").innerHTML = linhas(a[0]);
    $("#h-total").textContent = (situacoes[a[0]] || []).length;
    $("#h-falta").textContent = porCumprir(a[0]);
    $("#h-enc").textContent = a[0] === "2026/0142" ? "Paulo Domingos" : "Por registar";
  }
  if ($("#caixa")) {
    var lista = JSON.parse(localStorage.getItem("cd-mensagens") || "[]");
    if (!lista.length) $("#caixa").textContent = "Ainda não há mensagens.";
    lista.forEach(function (m) {
      var c = document.createElement("article"), t = document.createElement("b"), x = document.createElement("p");
      c.className = "aluno";
      t.textContent = m.de + " (" + m.perfil + ") · " + m.data;
      x.textContent = m.texto;
      c.append(t, x);
      $("#caixa").appendChild(c);
    });
  }
})();
