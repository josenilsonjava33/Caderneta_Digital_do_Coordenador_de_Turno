/* Listagem de alunos: pesquisa, filtros, edição e remoção (soft delete: a[5] = removido) */
var corpo = $("#tb-alunos tbody");
var podeGerir = document.documentElement.dataset.perfil === "direccao";
var codigos = (window.ESCOLA ? ESCOLA.turmas.filter(function (t) { return !t.removida; }).map(function (t) { return t.cod; }) : [])
  .filter(function (c, i, l) { return l.indexOf(c) === i; });
$("#ft").length = 1;
codigos.forEach(function (c) { $("#ft").add(new Option(c, c)); });

function gravarAlunos() {
  localStorage.setItem("cd-alunos", JSON.stringify(alunos));
  desenharAlunos();
}
function desenharAlunos() {
  var removidos = $("#removidos") && $("#removidos").checked;
  corpo.innerHTML = "";
  alunos.forEach(function (a) {
    if (!a[5] !== !removidos) return;
    var estado = a[5] ? "Removido" : a[4] ? "Activo" : "Inactivo";
    var tr = document.createElement("tr");
    tr.dataset.t = a[2];
    tr.dataset.e = estado;
    [["N.º de processo", a[0]], ["Nome", a[1]], ["Turma", a[2]], ["Género", a[3] === "M" ? "Masculino" : "Feminino"], ["Estado", estado], ["Acções", ""]].forEach(function (c) {
      var td = document.createElement("td");
      td.dataset.label = c[0];
      td.textContent = c[1];
      tr.appendChild(td);
    });
    tr.children[4].innerHTML = '<span class="badge' + (estado === "Activo" ? "" : " off") + '">' + estado + "</span>";
    var ver = document.createElement("a");
    ver.className = "btn sec sm";
    ver.href = "historico.html?p=" + encodeURIComponent(a[0]);
    ver.textContent = "Ver histórico";
    tr.lastChild.appendChild(ver);
    if (podeGerir) {
      var b = document.createElement("button");
      b.type = "button";
      b.className = "btn sec sm mais";
      b.textContent = "⋮";
      b.setAttribute("aria-label", "Acções para " + a[1]);
      b.addEventListener("click", function () {
        menuAccoes(b, a[5] ? [["Restaurar", function () { delete a[5]; gravarAlunos(); }]] : [
          ["Editar", function () { editarAluno(a); }],
          ["Remover", function () {
            if (confirm("Remover " + a[1] + "? O histórico fica guardado e pode restaurar depois.")) { a[5] = 1; gravarAlunos(); }
          }]
        ]);
      });
      tr.lastChild.appendChild(b);
    }
    corpo.appendChild(tr);
  });
  filtrar();
}
function editarAluno(a) {
  var turmas = codigos.indexOf(a[2]) < 0 ? [a[2]].concat(codigos) : codigos;
  editar("Editar aluno", [["proc", "N.º de processo", a[0]], ["nome", "Nome completo", a[1]], ["turma", "Turma", a[2], turmas],
    ["genero", "Género", a[3] === "M" ? "Masculino" : "Feminino", ["Masculino", "Feminino"]], ["estado", "Estado", a[4] ? "Activo" : "Inactivo", ["Activo", "Inactivo"]]], function (v) {
    if (alunos.some(function (x) { return x !== a && x[0] === v.proc; })) return "Já existe um aluno com este n.º de processo.";
    /* o historial acompanha o aluno se o n.º mudar */
    if (v.proc !== a[0] && situacoes[a[0]]) return "Este aluno tem historial: o n.º de processo não pode mudar.";
    a[0] = v.proc; a[1] = v.nome; a[2] = v.turma; a[3] = v.genero[0]; a[4] = v.estado === "Activo" ? 1 : 0;
    gravarAlunos();
  });
}
function filtrar() {
  var q = $("#q").value.toLowerCase().trim(), t = $("#ft").value, e = $("#fe").value, n = 0;
  $$("tr", corpo).forEach(function (r) {
    var ok = (!q || r.textContent.toLowerCase().indexOf(q) > -1) && (!t || r.dataset.t === t) && (!e || r.dataset.e === e);
    r.hidden = !ok;
    if (ok) n++;
  });
  $("#count").textContent = n + (n === 1 ? " aluno encontrado" : " alunos encontrados");
  $("#vazio").hidden = n > 0;
}
["q", "ft", "fe"].forEach(function (id) { $("#" + id).addEventListener("input", filtrar); });
if (podeGerir) {
  $("#count").insertAdjacentHTML("beforebegin", '<label class="turno"><input type="checkbox" id="removidos"> Mostrar removidos</label>');
  $("#removidos").addEventListener("change", function () { $("#fe").value = ""; desenharAlunos(); });
}
desenharAlunos();
