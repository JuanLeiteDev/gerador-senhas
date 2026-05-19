# Gerador de Senhas

Aplicação web simples para gerar senhas aleatórias com opções de tamanho e tipos de caracteres.

## Funcionalidades

- Geração de senhas com tamanho entre 6 e 64 caracteres.
- Opções para incluir letras maiúsculas, letras minúsculas, números e símbolos.
- Classificação da força da senha como `Fraca`, `Média` ou `Forte`.
- Botão para copiar a senha gerada.
- Histórico das 5 últimas senhas geradas, salvo em `historico.json`.

## Tecnologias

- Python 3.12
- Flask
- Gunicorn
- HTML, CSS e JavaScript
- Docker

## Como Executar Localmente

1. Crie e ative um ambiente virtual:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

2. Instale as dependências:

```bash
pip install -r requirements.txt
```

3. Inicie a aplicação:

```bash
python app.py
```

4. Acesse no navegador:

```text
http://127.0.0.1:5000
```

## Como Executar com Docker

1. Construa a imagem:

```bash
docker build -t gerador-senhas .
```

2. Execute o container:

```bash
docker run --rm -p 5000:5000 gerador-senhas
```

3. Acesse:

```text
http://127.0.0.1:5000
```

## Estrutura do Projeto

```text
.
├── app.py
├── Dockerfile
├── historico.json
├── requirements.txt
├── static
│   ├── script.js
│   └── style.css
└── templates
    └── index.html
```

## Rotas

- `GET /`: exibe o formulário, o resultado atual e o histórico.
- `POST /enviar`: recebe as opções do formulário e gera a senha.

## Observações

- A geração usa o módulo `secrets`, adequado para criar valores aleatórios com foco em segurança.
- O histórico é armazenado localmente em `historico.json`.
- Se nenhuma opção de caractere for selecionada, a senha não é gerada.
