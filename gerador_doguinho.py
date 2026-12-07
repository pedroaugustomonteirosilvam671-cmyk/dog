import requests
import webbrowser
import os

def gerar_pagina_petpix():
    endpoint = "https://dog.ceo/api/breeds/image/random"
    print("🐾 Conectando à PetPix para buscar um novo doguinho...")

    try:
        resposta = requests.get(endpoint, timeout=5)
        resposta.raise_for_status()
        dados = resposta.json()

        if dados.get("status") == "success":
            url_imagem = dados.get("message")
            
            partes_url = url_imagem.split("/")
            raca_bruta = partes_url[4] if len(partes_url) > 4 else "Raça Desconhecida"
            raca_formatada = raca_bruta.replace("-", " ").title()

            print(f"Sucesso! Raça: {raca_formatada}")
            print(f"URL: {url_imagem}")

            conteudo_html = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <title>PetPix - Gerador de Doguinhos</title>
    <style>
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background-color: #f0f2f5;
            display: flex;
            justify-content: center;
            align-items: center;
            height: 100vh;
            margin: 0;
        }}
        .card {{
            background: white;
            padding: 25px;
            border-radius: 16px;
            box-shadow: 0 8px 24px rgba(0,0,0,0.1);
            text-align: center;
            max-width: 450px;
        }}
        .logo {{
            color: #ff6b35;
            font-size: 28px;
            font-weight: bold;
            margin-bottom: 5px;
        }}
        .subtitulo {{
            color: #666;
            font-size: 14px;
            margin-bottom: 20px;
        }}
        img {{
            max-width: 100%;
            max-height: 380px;
            border-radius: 12px;
            object-fit: cover;
        }}
        .raca {{
            margin-top: 15px;
            font-size: 20px;
            font-weight: 600;
            color: #333;
        }}
        .dica {{
            margin-top: 12px;
            font-size: 12px;
            color: #888;
        }}
    </style>
</head>
<body>
    <div class="card">
        <div class="logo">🐾 PetPix</div>
        <div class="subtitulo">Seu feed diário de fofura canina</div>
        <img src="{url_imagem}" alt="Foto de {raca_formatada}">
        <div class="raca">Raça: {raca_formatada}</div>
        <div class="dica">Rode o script novamente no terminal para sortear outro doguinho!</div>
    </div>
</body>
</html>"""

            caminho_html = os.path.abspath("petpix_preview.html")
            with open(caminho_html, "w", encoding="utf-8") as arquivo:
                arquivo.write(conteudo_html)

            print("Abrindo cartão da PetPix no navegador...")
            webbrowser.open(f"file://{caminho_html}")
        else:
            print("A API não retornou uma imagem válida.")

    except requests.exceptions.Timeout:
        print("Erro: Tempo de conexão esgotado (timeout).")
    except requests.exceptions.RequestException as erro:
        print(f"Erro na requisição HTTP: {erro}")

if __name__ == "__main__":
    gerar_pagina_petpix()