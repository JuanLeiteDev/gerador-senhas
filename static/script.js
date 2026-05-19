
let medidor = document.querySelector('div.medidor')

if(medidor){
    let forca = medidor.dataset.forca
    let barras = document.querySelectorAll('div.barra')
    let paragrafo = document.querySelector('p#forca')
    let msg = String(`Força: ${forca} Número de barras: ${barras.length}`)    

    let quantidadeAtiva = 0
    let classeForca = ""
    if(forca === "Fraca"){quantidadeAtiva = 1; classeForca = "fraca"}
    else if(forca === "Média"){quantidadeAtiva = 2; classeForca = "media"}
    else {quantidadeAtiva = 3; classeForca = "forte"}

    for(let i = 0;i < quantidadeAtiva; i++){
        barras[i].classList.add("ativa", classeForca)
    }
    paragrafo.classList.add(classeForca)
    medidor.style.display = "flex"
}


function copia(){
    const senha = document.getElementById("senha");
    const msg = document.getElementById("mensagem-copia");

    navigator.clipboard.writeText(senha.innerText);

    msg.style.color = "orangered"
    msg.innerText = "Senha copiada!"
}

function validaOpcoes(){
    let tamanho = Number(document.getElementById("ilen").value)
    let erro = document.querySelector('span#erro')

    const botoes = document.querySelectorAll("div.block-card input[type='checkbox']")
    let ok = false
    for(let i = 0; i < botoes.length; i++){
        ok = ok || botoes[i].checked
    }

    if(!ok){
        erro.style.display = "block"
        erro.innerText = "Selecione pelo menos um dos campos!"
        return false
    }

    if(tamanho > 64){
        erro.style.display = "block"
        erro.innerText = "Tamanho máximo da senha: 64"
        return false
    } else if(tamanho < 6){
        erro.style.display = "block"
        erro.innerText = "Tamanho mínimo da senha: 6"
        return false
    }

    document.getElementById("meuFormulario").submit()
}