from flask import Flask, request, redirect
import urllib.parse

app = Flask(__name__)

# Arquivo onde as vítimas serão salvas
LOG_FILE = "victims.txt"

@app.route('/go')
def capture():
    # 1. Captura o link de destino da URL (ex: /go?url=google.com)
    target_url = request.args.get('url')
    
    if not target_url:
        return "URL não fornecida", 400

    # 2. Coleta o máximo de informações automáticas do cabeçalho HTTP
    # O IP real geralmente está no 'X-Forwarded-For' se houver proxy, senão no remote_addr
    ip_address = request.headers.get('X-Forwarded-For', request.remote_addr)
    user_agent = request.headers.get('User-Agent')
    language = request.headers.get('Accept-Language')
    
    # Monta a string de dados
    log_entry = (
        f"--- Nova Vítima ---\n"
        f"IP: {ip_address}\n"
        f"Navegador/OS: {user_agent}\n"
        f"Idioma: {language}\n"
        f"Destino: {target_url}\n"
        f"------------------\n\n"
    )

    # 3. Salva no arquivo localmente
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(log_entry)

    print(f"[!] Dados capturados do IP: {ip_address}")

    # 4. Redireciona a pessoa para o link original instantaneamente
    # Adicionamos o protocolo http se não existir para evitar erro de redirecionamento
    if not target_url.startswith(('http://', 'https://')):
        target_url = 'http://' + target_url

    return redirect(target_url)

if __name__ == "__main__":
    # Roda o servidor na porta 80 (porta padrão HTTP)
    # Nota: Para rodar na porta 80, você precisará de privilégios de administrador
    app.run(host='0.0.0.0', port=80)
