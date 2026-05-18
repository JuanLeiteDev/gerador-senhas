function copia(){
    const senha = document.getElementById('#senha');
    navigator.clipboard.writeText(senha.innerText);
    senha.style.borderColor = "chartreuse"
    senha.style.color = "chartreuse"
    senha.innerText = "Senha copiada!"
}