/* Tema claro/escuro: a página abre sempre em claro; a escolha fica guardada. */
(function () {
  var root = document.documentElement;
  function atual() { return root.getAttribute("data-theme") || "light"; }
  try {
    var guardado = localStorage.getItem("tema");
    if (guardado === "dark" || guardado === "light") root.setAttribute("data-theme", guardado);
  } catch (e) {}
  var SVG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">';
  var LUA = SVG + '<path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg>';
  var SOL = SVG + '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg>';
  function rotulo() {
    var botoes = document.querySelectorAll(".tema");
    var escuro = atual() === "dark", texto = escuro ? "Modo claro" : "Modo escuro";
    for (var i = 0; i < botoes.length; i++) {
      botoes[i].innerHTML = escuro ? SOL : LUA;
      botoes[i].setAttribute("aria-label", texto);
      botoes[i].setAttribute("data-dica", texto);
    }
  }
  document.addEventListener("DOMContentLoaded", function () {
    var cab = document.querySelector(".top .in");
    if (!cab) return;
    var b = document.createElement("button");
    b.type = "button";
    b.className = "tema dica";
    b.addEventListener("click", function () {
      var novo = atual() === "dark" ? "light" : "dark";
      root.setAttribute("data-theme", novo);
      try { localStorage.setItem("tema", novo); } catch (e) {}
      rotulo();
    });
    cab.appendChild(b);
    rotulo();
  });
})();
