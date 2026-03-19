const Email_correto = "teste@gmail.com"
const Senha_correta = "Teste*123"


function aplicarEfeitoTremer(elemento) {
elemento.classList.add("shake");
// Remove a classe após a animação para poder reutilizar depois
setTimeout(() => elemento.classList.remove("shake"), 400);
}

function togglePassword() {
  const passwordField = document.getElementById('password');
  const eyeIcon = document.getElementById('eyeIcon');


    // Alterna o tipo do campo de senha
    const type = passwordField.getAttribute('type') === 'password' ? 'text' : 'password';
    passwordField.setAttribute('type', type);


    // Alterna o ícone do olhinho
    if (type === 'password') {
      eyeIcon.classList.remove('bi-eye');
      eyeIcon.classList.add('bi-eye-slash');
    } else {
      eyeIcon.classList.remove('bi-eye-slash');
      eyeIcon.classList.add('bi-eye');
    }
  }