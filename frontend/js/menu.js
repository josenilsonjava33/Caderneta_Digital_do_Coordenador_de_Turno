/* Menu de acções (⋮) de cada linha e janela de edição */
function menuAccoes(botao, itens) {
  var m = $("#menu-linha");
  if (m) m.remove();
  m = document.createElement("div");
  m.id = "menu-linha";
  itens.forEach(function (i) {
    var b = document.createElement("button");
    b.type = "button";
    b.textContent = i[0];
    b.addEventListener("click", function () { m.remove(); i[1](); });
    m.appendChild(b);
  });
  document.body.appendChild(m);
  var r = botao.getBoundingClientRect();
  m.style.top = Math.min(r.bottom + 4, innerHeight - m.offsetHeight - 8) + "px";
  m.style.left = Math.max(8, r.right - m.offsetWidth) + "px";
  $("button", m).focus();
  function fora(e) {
    if (e.type === "keydown" ? e.key !== "Escape" : m.contains(e.target)) return;
    m.remove();
    ["click", "keydown"].forEach(function (t) { document.removeEventListener(t, fora); });
    window.removeEventListener("scroll", fora);
  }
  setTimeout(function () {
    document.addEventListener("click", fora);
    document.addEventListener("keydown", fora);
    window.addEventListener("scroll", fora);
  });
}
/* campos: [nome, etiqueta, valor, opções]; guardar devolve uma mensagem de erro ou nada */
function editar(titulo, campos, guardar) {
  var d = document.createElement("dialog"), f = document.createElement("form");
  d.setAttribute("aria-label", titulo);
  f.innerHTML = "<h2></h2>";
  f.firstChild.textContent = titulo;
  campos.forEach(function (c) {
    var div = document.createElement("div"), l = document.createElement("label"), i = document.createElement(c[3] ? "select" : "input");
    div.className = "field";
    l.textContent = c[1];
    l.htmlFor = i.id = "ed-" + c[0];
    i.name = c[0];
    i.required = true;
    (c[3] || []).forEach(function (o) { i.add(new Option(o, o)); });
    i.value = c[2];
    div.append(l, i);
    f.appendChild(div);
  });
  f.insertAdjacentHTML("beforeend", '<p class="err" role="alert"></p><div class="actions"><button class="btn" type="submit">Guardar</button><button class="btn sec" type="button">Cancelar</button></div>');
  d.appendChild(f);
  document.body.appendChild(d);
  $("button[type=button]", f).addEventListener("click", function () { d.close(); });
  d.addEventListener("close", function () { d.remove(); });
  f.addEventListener("submit", function (e) {
    e.preventDefault();
    var v = {};
    campos.forEach(function (c) { v[c[0]] = f.elements[c[0]].value.trim(); });
    var problema = campos.some(function (c) { return !v[c[0]]; }) ? "Preencha todos os campos." : guardar(v);
    if (problema) $(".err", f).textContent = problema;
    else d.close();
  });
  d.showModal();
}
