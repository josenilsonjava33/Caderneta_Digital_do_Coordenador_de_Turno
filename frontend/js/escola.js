/* Ano lectivo, turnos, coordenadores, funcionários e turmas (guardado no navegador, sem backend) */
(function () {
  var TURNOS = ["Manhã", "Tarde", "Noite"];
  function P(id, nome, cargo, turmas) { return { id: id, nome: nome, email: nome.split(" ")[0].toLowerCase() + "@escola.co.ao", cargo: cargo, turmas: turmas || [] }; }
  function T(cod, curso, classe, turno) { return { cod: cod, curso: curso, classe: classe, turno: turno, ano: "2026/2027" }; }
  var e = JSON.parse(localStorage.getItem("cd-escola") || "null") || {
    ano: "2026/2027",
    anos: { "2026/2027": { turnos: ["Manhã", "Tarde"], coord: { "Manhã": 1 } } },
    func: [P(1, "Carlos Mbala", "Professor"), P(2, "Teresa Quissanga", "Professor", ["INF-10A-M", "INF-11A-M"]), P(3, "João Baptista", "Professor", ["ELE-10B-T"]), P(4, "Marta Domingos", "Secretário"), P(5, "Pedro Calunga", "Professor"), P(6, "Ana Sapalo", "Direcção")],
    turmas: [T("INF-10A-M", "Informática", "10.ª", "Manhã"), T("INF-11A-M", "Informática", "11.ª", "Manhã"), T("ELE-10B-T", "Electricidade", "10.ª", "Tarde"), T("MEC-12A-T", "Mecânica", "12.ª", "Tarde")]
  };
  function ano() { return e.anos[e.ano]; }
  function pessoa(id) { return e.func.filter(function (f) { return f.id === id; })[0]; }
  function turnoDe(id) { return TURNOS.filter(function (t) { return ano().coord[t] === id; })[0]; }
  function turmasDoAno(removidas) { return e.turmas.filter(function (t) { return t.ano === e.ano && !t.removida === !removidas; }); }
  function turmasDe(f) { return f.turmas.filter(function (c) { return !e.turmas.some(function (t) { return t.cod === c && t.removida; }); }); }
  window.ESCOLA = e;
  function esc(t) { return String(t).replace(/[&<>"]/g, function (c) { return "&#" + c.charCodeAt(0) + ";"; }); }
  function opcoes(l, primeiro) { return '<option value="">' + primeiro + "</option>" + l.map(function (o) { return '<option value="' + esc(o[0]) + '">' + esc(o[1]) + "</option>"; }).join(""); }
  function linha(cols) { return "<tr>" + cols.map(function (c) { return '<td data-label="' + c[0] + '">' + c[1] + "</td>"; }).join("") + "</tr>"; }
  function gravar() { localStorage.setItem("cd-escola", JSON.stringify(e)); desenhar(); }
  function aviso(t) {
    var a = $("#aviso");
    if (a) { a.hidden = false; a.textContent = t; }
  }

  function desenhar() {
    var activos = ano().turnos;
    if ($("#ano")) {
      $("#ano").innerHTML = Object.keys(e.anos).map(function (a) { return "<option" + (a === e.ano ? " selected" : "") + ">" + a + "</option>"; }).join("");
      $("#turnos").innerHTML = TURNOS.map(function (t) {
        var on = activos.indexOf(t) > -1, c = pessoa(ano().coord[t]);
        var livres = e.func.filter(function (f) { return f.cargo !== "Direcção" && !turnoDe(f.id); }).map(function (f) { return [f.id, f.nome + " (" + f.cargo + ")"]; });
        return '<section class="painel' + (on ? " destaque" : "") + '"><h2>' + t + '</h2><label class="turno"><input type="checkbox" data-turno="' + t + '"' + (on ? " checked" : "") + "> Activo em " + e.ano + "</label>" +
          (!on ? '<p class="note">Turno inactivo neste ano.</p>' :
            "<p>Coordenador: <b>" + (c ? esc(c.nome) : "por nomear") + "</b>" + (c ? "<br><small>Cargo de origem: " + c.cargo + "</small>" : "") + "</p>" +
            '<select data-nomear="' + t + '" aria-label="Coordenador do turno da ' + t + '">' + opcoes(livres, c ? "Substituir por…" : "Nomear funcionário…") + "</select>" +
            (c ? '<button type="button" class="btn sec sm" data-exonerar="' + t + '">Retirar do cargo</button>' : "")) + "</section>";
      }).join("");
    }
    if ($("#tb-func")) {
      $("#tb-func").innerHTML = e.func.map(function (f) {
        var t = turnoDe(f.id);
        return linha([["Nome", esc(f.nome)], ["E-mail", esc(f.email)], ["Cargo actual", t ? '<span class="badge">Coordenador · ' + t + "</span>" : f.cargo], ["Turmas", turmasDe(f).join(", ") || "—"]]);
      }).join("");
      var sem = e.func.filter(function (f) { return f.cargo === "Professor" && !turnoDe(f.id) && !turmasDe(f).length; });
      var disp = turmasDoAno().filter(function (t) { return activos.indexOf(t.turno) > -1; }).map(function (t) { return [t.cod, t.cod + " · " + t.turno]; });
      $("#tb-sem").innerHTML = sem.map(function (f) {
        return linha([["Professor", esc(f.nome)], ["Enquadrar numa turma", '<select data-enquadrar="' + f.id + '" aria-label="Turma para ' + esc(f.nome) + '">' + opcoes(disp, "Escolher turma…") + "</select>"]]);
      }).join("") || '<tr><td colspan="2">Todos os professores têm turma.</td></tr>';
    }
    if ($("#tb-turmas")) {
      $("#sub").textContent = "Turmas do ano lectivo " + e.ano + ".";
      $("#turno").innerHTML = opcoes(activos.map(function (t) { return [t, t]; }), "Seleccione");
      var rem = $("#removidas").checked;
      $("#tb-turmas").innerHTML = turmasDoAno(rem).map(function (t) {
        var on = activos.indexOf(t.turno) > -1;
        var profs = e.func.filter(function (f) { return f.turmas.indexOf(t.cod) > -1; }).map(function (f) { return esc(f.nome); }).join(", ");
        return linha([["Código", esc(t.cod)], ["Curso", t.curso], ["Classe", t.classe], ["Turno", t.turno], ["Professores", profs || "—"], ["Estado", '<span class="badge' + (on ? "" : " off") + '">' + (t.removida ? "Removida" : on ? "Activa" : "Inactiva") + "</span>"], ["Acções", '<button type="button" class="btn sec sm mais" data-turma="' + e.turmas.indexOf(t) + '" aria-label="Acções para ' + esc(t.cod) + '">⋮</button>']]);
      }).join("") || '<tr><td colspan="7">' + (rem ? "Não há turmas removidas." : "Ainda não há turmas neste ano.") + '</td></tr>';
    }
    if ($("#f-reg #turma")) $("#turma").innerHTML = opcoes(turmasDoAno().filter(function (t) { return activos.indexOf(t.turno) > -1; }).map(function (t) { return [t.cod, t.cod]; }), "Seleccione a turma");
  }

  document.addEventListener("change", function (ev) {
    var el = ev.target, d = el.dataset, a = ano();
    if (el.id === "removidas") desenhar();
    else if (el.id === "ano") { e.ano = el.value; gravar(); }
    else if (d.turno) {
      if (el.checked) a.turnos.push(d.turno);
      else {
        if (a.coord[d.turno] && !confirm("Desactivar o turno retira o coordenador do cargo. Continuar?")) { el.checked = true; return; }
        a.turnos.splice(a.turnos.indexOf(d.turno), 1);
        delete a.coord[d.turno];
      }
      gravar();
    } else if (d.nomear && el.value) {
      var novo = pessoa(+el.value), antigo = pessoa(a.coord[d.nomear]);
      novo.turmas = [];
      a.coord[d.nomear] = novo.id;
      gravar();
      aviso(novo.nome + " é agora coordenador do turno da " + d.nomear + " e deixa as outras funções." + (antigo ? " " + antigo.nome + " volta ao cargo de " + antigo.cargo + "." : ""));
    } else if (d.enquadrar && el.value) { pessoa(+d.enquadrar).turmas.push(el.value); gravar(); }
  });
  document.addEventListener("click", function (ev) {
    var t = ev.target.dataset.exonerar;
    if (t) {
      var f = pessoa(ano().coord[t]);
      delete ano().coord[t];
      gravar();
      aviso(f.nome + " deixou a coordenação e volta ao cargo de " + f.cargo + (f.cargo === "Professor" ? ". Está na lista de professores sem turma." : "."));
    }
    if (ev.target.dataset.turma) menuTurma(ev.target, e.turmas[+ev.target.dataset.turma]);
    if (ev.target.id === "novo-ano") {
      var ultimo = Math.max.apply(null, Object.keys(e.anos).map(function (a) { return parseInt(a, 10); }));
      e.ano = ultimo + 1 + "/" + (ultimo + 2);
      e.anos[e.ano] = { turnos: [], coord: {} };
      gravar();
      aviso("Ano " + e.ano + " aberto. Active os turnos e nomeie os coordenadores.");
    }
  });
  function menuTurma(botao, t) {
    function repetida(cod) { return e.turmas.some(function (x) { return x !== t && x.ano === t.ano && x.cod === cod; }); }
    menuAccoes(botao, t.removida ? [["Restaurar", function () { delete t.removida; gravar(); }]] : [
      ["Editar", function () {
        var turnos = ano().turnos.indexOf(t.turno) < 0 ? [t.turno].concat(ano().turnos) : ano().turnos;
        editar("Editar turma", [["cod", "Código", t.cod], ["curso", "Curso", t.curso, ["Informática", "Electricidade", "Mecânica"]],
          ["classe", "Classe", t.classe, ["10.ª", "11.ª", "12.ª", "13.ª"]], ["turno", "Turno", t.turno, turnos]], function (v) {
          var cod = v.cod.toUpperCase(), antigo = t.cod;
          if (repetida(cod)) return "Já existe uma turma com este código.";
          t.cod = cod; t.curso = v.curso; t.classe = v.classe; t.turno = v.turno;
          if (cod !== antigo) {
            e.func.forEach(function (f) { f.turmas = f.turmas.map(function (c) { return c === antigo ? cod : c; }); });
            alunos.forEach(function (a) { if (a[2] === antigo) a[2] = cod; });
            localStorage.setItem("cd-alunos", JSON.stringify(alunos));
          }
          gravar();
        });
      }],
      ["Remover", function () {
        var n = alunos.filter(function (a) { return a[2] === t.cod && !a[5]; }).length;
        if (confirm("Remover a turma " + t.cod + "? " + (n ? "Tem " + n + " aluno(s), que ficam registados. " : "") + "Pode restaurar depois.")) { t.removida = true; gravar(); }
      }]
    ]);
  }

  if ($("#f-func")) $("#f-func form").addEventListener("submit", function (ev) {
    ev.preventDefault();
    e.func.push({ id: Date.now(), nome: $("#nome").value.trim(), email: $("#mail").value.trim(), cargo: $("#cargo").value, turmas: [] });
    this.reset();
    fechar($("#f-func"));
    gravar();
    aviso("Funcionário registado.");
  });
  if ($("#f-tur")) $("#f-tur form").addEventListener("submit", function (ev) {
    ev.preventDefault();
    var cod = $("#cod").value.trim().toUpperCase();
    if (turmasDoAno().some(function (t) { return t.cod === cod; })) { $("#cod").setCustomValidity("Já existe uma turma com este código."); $("#cod").reportValidity(); return; }
    e.turmas.push({ cod: cod, curso: $("#curso").value, classe: $("#classe").value, turno: $("#turno").value, ano: e.ano });
    this.reset();
    fechar($("#f-tur"));
    gravar();
    aviso("Turma " + cod + " adicionada.");
  });
  if ($("#cod")) $("#cod").addEventListener("input", function () { this.setCustomValidity(""); });
  desenhar();
})();
