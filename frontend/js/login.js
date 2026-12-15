/* Login: valida os campos visualmente no cliente e permite o envio real ao servidor Flask. */
$("#ver").addEventListener("click", function () {
  var s = $("#senha"), v = s.type === "password";
  s.type = v ? "text" : "password";
  var texto = v ? "Ocultar palavra-passe" : "Mostrar palavra-passe";
  this.classList.toggle("visivel", v);
  this.setAttribute("aria-label", texto);
  this.setAttribute("data-dica", texto);
});

$("#f-login").addEventListener("submit", function (ev) {
  var n = 0, primeiro;
  var email = $("#email").value.trim(), senha = $("#senha").value;

  if (!/^\S+@\S+\.\S+$/.test(email)) {
    erro("email", "Escreva um e-mail válido, por exemplo nome@escola.co.ao.");
    n++;
    primeiro = primeiro || $("#email");
  } else {
    erro("email");
  }

  if (senha.length < 6) {
    erro("senha", "A palavra-passe tem pelo menos 6 caracteres.");
    n++;
    primeiro = primeiro || $("#senha");
  } else {
    erro("senha");
  }

  resumo($("#login-alert"), n);

  // Só impede o envio ao servidor Flask se houver erros de preenchimento nos campos
  if (n) {
    ev.preventDefault();
    primeiro.focus();
  }
});

/* Vindo de um atalho da página inicial, preenche o e-mail de demonstração */
var conta = new URLSearchParams(location.search).get("conta");
if (conta && /^[a-z]+$/.test(conta)) {
  if (conta === "direccao") {
    $("#email").value = "direcao@escola.co.ao";
  } else {
    $("#email").value = conta + "@escola.co.ao";
  }
}