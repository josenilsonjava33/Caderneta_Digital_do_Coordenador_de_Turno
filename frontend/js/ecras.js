var SEM_COORD = "Coordenador por nomear";
/* Só interface: abre formulários, valida e filtra. A gravação vem com o backend. */
$$("[data-abrir]").forEach(function (b) {
  b.addEventListener("click", function () {
    var s = $("#" + b.dataset.abrir);
    $$("main section.formcard").forEach(function (o) { o.hidden = o !== s; });
    s.hidden = false;
    $("main").classList.add("a-registar");
    if ($("#feito")) $("#feito").remove();
    $("input,select,textarea", s).focus();
  });
});
$$("[data-fechar]").forEach(function (b) {
  b.addEventListener("click", function () { fechar(b.closest("section")); });
});
$$("form[data-req]").forEach(function (f) {
  f.addEventListener("submit", function (ev) {
    ev.preventDefault();
    var n = 0, primeiro;
    if (f.parentNode.id === "f-oc" && $(".conta .pill span").textContent === SEM_COORD) {
      var av = $(".alert", f.parentNode);
      av.hidden = false;
      av.className = "alert";
      av.textContent = "Não há coordenador nomeado. A Direcção tem de nomear um antes de registar ocorrências.";
      return;
    }
    f.dataset.req.split(" ").forEach(function (id) {
      var c = $("#" + id), grupo = c.tagName === "FIELDSET";
      var falta = grupo ? !$("input:checked", c) : !c.value.trim();
      erro(id, falta ? (grupo ? "Escolha pelo menos um aluno." : "Preencha este campo.") : "");
      if (falta) { n++; primeiro = primeiro || (grupo ? $("input", c) : c); }
    });
    var a = $(".alert", f.parentNode);
    resumo(a, n);
    if (n) { primeiro.focus(); return; }
    var texto = f.parentNode.id === "f-oc" ? guardarOcorrencia() : "Dados válidos. A gravação será ligada na próxima fase.";
    var m = document.createElement("div");
    m.id = "feito";
    m.className = "alert ok";
    m.setAttribute("role", "status");
    m.textContent = texto;
    f.reset();
    fechar(f.parentNode);
    $("main .head").after(m);
    m.scrollIntoView({ block: "nearest" });
  });
});
function filtrarTabela() {
  var valores = $$("[data-filtro]").map(function (c) { return c.value.toLowerCase().trim(); }), n = 0;
  $$("tbody tr").forEach(function (r) {
    r.hidden = !valores.every(function (v) { return r.textContent.toLowerCase().indexOf(v) > -1; });
    if (!r.hidden) n++;
  });
  $("#vazio").hidden = n > 0;
}
$$("[data-filtro]").forEach(function (c) { c.addEventListener("input", filtrarTabela); });

/* Ocorrências: vários alunos, de turmas diferentes, na mesma ocorrência */
function marcados() { return $$("#envolvidos input:checked"); }

(function () {
  var f = $("#f-oc form");
  if (!f) return;
  var q = $("#qa"), qt = $("#qt"), lista = $("#resultados"), sel = $("#sel");
  function simples(t) { return t.normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase(); }
  function contar() {
    var n = marcados().length;
    $("#escolhidos").textContent = n ? n + (n === 1 ? " aluno escolhido" : " alunos escolhidos") : "Nenhum aluno escolhido.";
  }
  function juntar(a) {
    var chip = document.createElement("button"), c = document.createElement("input");
    chip.type = "button";
    chip.className = "chip";
    chip.textContent = a[1] + " · " + a[2] + "  ✕";
    chip.setAttribute("aria-label", "Retirar " + a[1]);
    c.type = "checkbox";
    c.hidden = true;
    c.checked = true;
    c.value = a[1];
    c.dataset.turma = a[2];
    c.dataset.proc = a[0];
    chip.appendChild(c);
    chip.addEventListener("click", function () { chip.remove(); contar(); procurar(); });
    sel.appendChild(chip);
    q.value = "";
    contar();
    procurar();
    q.focus();
  }
  function procurar() {
    var texto = simples(q.value.trim()), turma = qt.value;
    lista.innerHTML = "";
    if (!texto) { $("#info").textContent = "Comece a escrever o nome do aluno."; return; }
    var usados = marcados().map(function (c) { return c.dataset.proc; });
    var achados = alunos.filter(function (a) {
      return !a[5] && usados.indexOf(a[0]) < 0 && (!turma || a[2] === turma) && simples(a[0] + " " + a[1]).indexOf(texto) > -1;
    });
    achados.forEach(function (a) {
      var li = document.createElement("li"), b = document.createElement("button");
      b.type = "button";
      b.textContent = "+ " + a[1] + " · " + a[2] + " · " + a[0];
      b.addEventListener("click", function () { juntar(a); });
      li.appendChild(b);
      lista.appendChild(li);
    });
    $("#info").textContent = !achados.length ? "Nenhum aluno encontrado." : achados.length + (achados.length === 1 ? " aluno encontrado" : " alunos encontrados");
  }
  q.addEventListener("input", procurar);
  qt.addEventListener("change", procurar);
  q.addEventListener("keydown", function (ev) {
    if (ev.key !== "Enter") return;
    ev.preventDefault();
    var primeiro = $("button", lista);
    if (primeiro) primeiro.click();
  });
  f.addEventListener("reset", function () {
    sel.innerHTML = "";
    setTimeout(function () { contar(); procurar(); });
  });
  procurar();
})();

/* Acrescenta a ocorrência à tabela (só nesta sessão) e devolve a confirmação */
function guardarOcorrencia() {
    var m = marcados(), turmas = [];
    m.forEach(function (c) { if (turmas.indexOf(c.dataset.turma) < 0) turmas.push(c.dataset.turma); });
    var g = $("#grav").value;
    var dados = [
      ["Data", $("#data").value.slice(0, 10).split("-").reverse().join("/")],
      ["Alunos", m.map(function (c) { return c.value; }).join(", ")],
      ["Turma", turmas.join(", ")],
      ["Tipo", $("#tipo").value],
      ["Gravidade", g],
      ["Registada por", $(".conta .pill span").textContent],
    ["Acções", "Registada agora"]
    ];
    /* O nome de quem registou fica gravado com a ocorrência e nunca é recalculado */
  var guardadas = JSON.parse(localStorage.getItem("cd-ocorrencias") || "[]");
  guardadas.push(dados);
  localStorage.setItem("cd-ocorrencias", JSON.stringify(guardadas));
  linhaOcorrencia(dados);
  return "Ocorrência acrescentada à lista, com " + m.length + (m.length === 1 ? " aluno." : " alunos.") + " Fica guardada neste navegador.";
}

function linhaOcorrencia(dados) {
  var tr = document.createElement("tr");
  dados.forEach(function (d) {
    var td = document.createElement("td");
    td.dataset.label = d[0];
    if (d[0] === "Gravidade") {
      var b = document.createElement("span");
      b.className = "badge " + (d[1] === "Leve" ? "off" : "warn");
      b.textContent = d[1];
      td.appendChild(b);
    } else td.textContent = d[1];
    tr.appendChild(td);
  });
  $("tbody").prepend(tr);
}
if ($("#f-oc")) JSON.parse(localStorage.getItem("cd-ocorrencias") || "[]").forEach(linhaOcorrencia);

function fechar(s) {
  s.hidden = true;
  $$(".alert", s).forEach(function (a) { a.hidden = true; });
  $("main").classList.remove("a-registar");
}
