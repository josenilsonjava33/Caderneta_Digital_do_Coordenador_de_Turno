/* Funções partilhadas pelos formulários */
function $(s, r) { return (r || document).querySelector(s); }
function $$(s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); }

/* Mostra ou esconde a mensagem de erro de um campo (id do campo, texto do erro) */
function erro(id, msg) {
  var e = $("#e-" + id), c = $("#" + id);
  if (!e) return;
  e.textContent = msg || "";
  e.hidden = !msg;
  if (c) c.setAttribute("aria-invalid", msg ? "true" : "false");
}

/* Mensagem-resumo no topo do formulário */
function resumo(box, n) {
  box.hidden = !n;
  box.className = "alert";
  box.textContent = n ? "Existem " + n + (n == 1 ? " campo" : " campos") + " por corrigir. Reveja as mensagens a vermelho." : "";
}
