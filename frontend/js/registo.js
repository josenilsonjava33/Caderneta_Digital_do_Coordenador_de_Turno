/* Registo de aluno: só valida os campos. A gravação vem na próxima fase. */
$("#f-reg").addEventListener("submit", function (ev) {
  ev.preventDefault();
  var n = 0, primeiro, f = this;
  function verificar(id, invalido, msg) {
    if (invalido) { erro(id, msg); n++; primeiro = primeiro || $("#" + id); } else erro(id);
  }
  verificar("proc", !/^\d{4}\/\d{4}$/.test($("#proc").value.trim()), "Indique o n.º de processo no formato 2026/0150.");
  verificar("nome", $("#nome").value.trim().split(/\s+/).length < 2, "Escreva o nome completo, com pelo menos dois nomes.");
  verificar("nasc", !$("#nasc").value, "Escolha a data de nascimento.");
  if (!f.querySelector('input[name="gen"]:checked')) {
    erro("gen", "Seleccione o género."); n++; primeiro = primeiro || f.querySelector('input[name="gen"]');
  } else erro("gen");
  verificar("turma", !$("#turma").value, "Seleccione a turma do aluno.");
  var aviso = $("#reg-alert");
  resumo(aviso, n);
  if (n) { primeiro.focus(); return; }
  aviso.hidden = false;
  aviso.className = "alert ok";
  aviso.textContent = "Pré-visualização: os dados estão válidos. A gravação será ligada na próxima fase.";
  aviso.scrollIntoView({ block: "nearest" });
});

/* Ficha ao lado do formulário: mostra o que já foi preenchido */
(function () {
  var f = $("#f-reg");
  function ficha() {
    var nome = $("#nome").value.trim(), proc = $("#proc").value.trim(), nasc = $("#nasc").value;
    var turma = $("#turma").value, gen = f.querySelector('input[name="gen"]:checked');
    var partes = nome.split(/\s+/).filter(Boolean);
    $("#v-ini").textContent = partes.length ? (partes[0][0] + (partes.length > 1 ? partes[partes.length - 1][0] : "")).toUpperCase() : "?";
    $("#v-nome").textContent = nome || "Nome do aluno";
    $("#v-proc").textContent = proc || "—";
    $("#v-nasc").textContent = nasc ? nasc.split("-").reverse().join("/") : "—";
    $("#v-gen").textContent = gen ? (gen.value === "M" ? "Masculino" : "Feminino") : "—";
    $("#v-turma").textContent = turma || "—";
    var n = [nome, proc, nasc, gen, turma].filter(Boolean).length;
    $("#v-prog").value = n;
    $("#v-conta").textContent = n + " de 5 campos preenchidos";
  }
  f.addEventListener("input", ficha);
  f.addEventListener("change", ficha);
  ficha();
})();
