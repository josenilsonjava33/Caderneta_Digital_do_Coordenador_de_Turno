/* Fotografia de aluno ou utilizador: valida e mostra a pré-visualização (ainda não é guardada) */
(function () {
  var campo = $("#foto"), ver = $(".foto-ver"), tirar = $(".foto-tirar"), ficha = $("#v-ini");
  function mostrar(url) {
    ver.hidden = tirar.hidden = !url;
    if (url) ver.src = url; else ver.removeAttribute("src");
    if (!ficha) return;
    ficha.style.backgroundImage = url ? "url(" + url + ")" : "";
    ficha.classList.toggle("com-foto", !!url);
  }
  campo.addEventListener("change", function () {
    var f = campo.files[0], problema = "";
    if (f && !/^image\/(jpeg|png|webp)$/.test(f.type)) problema = "Escolha uma imagem JPG, PNG ou WebP.";
    else if (f && f.size > 2 * 1024 * 1024) problema = "A imagem tem mais de 2 MB. Escolha uma menor.";
    erro("foto", problema);
    if (problema) campo.value = "";
    mostrar(f && !problema ? URL.createObjectURL(f) : "");
  });
  tirar.addEventListener("click", function () { campo.value = ""; mostrar(""); campo.focus(); });
  campo.form.addEventListener("reset", function () { erro("foto", ""); mostrar(""); });
})();
