/* Login: só valida os campos. A ligação ao servidor vem na próxima fase. */
$("#ver").addEventListener("click", function () {
  var s = $("#senha"), v = s.type === "password";
  s.type = v ? "text" : "password";
  var texto = v ? "Ocultar palavra-passe" : "Mostrar palavra-passe";
  this.classList.toggle("visivel", v);
  this.setAttribute("aria-label", texto);
  this.setAttribute("data-dica", texto);
});

$("#f-login").addEventListener("submit", function (ev) {
  ev.preventDefault();
  var n = 0, primeiro;
  var email = $("#email").value.trim(), senha = $("#senha").value;
  if (!/^\S+@\S+\.\S+$/.test(email)) {
    erro("email", "Escreva um e-mail válido, por exemplo nome@escola.co.ao."); n++; primeiro = primeiro || $("#email");
  } else erro("email");
  if (senha.length < 8) {
    erro("senha", "A palavra-passe tem pelo menos 8 caracteres."); n++; primeiro = primeiro || $("#senha");
  } else erro("senha");
  resumo($("#login-alert"), n);
  if (n) { primeiro.focus(); return; }
  var perfil = email.split("@")[0].toLowerCase();
  var inicio = { direccao: "alunos", coordenador: "ocorrencias", professor: "professor", aluno: "aluno" }[perfil];
  if (!inicio) { erro("email", "Conta desconhecida. Use uma das contas de demonstração."); $("#email").focus(); return; }
  sessionStorage.setItem("cd-perfil", perfil);
  location.href = inicio + ".html";
});

/* Vindo de um atalho da página inicial, preenche o e-mail de demonstração */
var conta = new URLSearchParams(location.search).get("conta");
if (conta && /^[a-z]+$/.test(conta)) $("#email").value = conta + "@escola.co.ao";
