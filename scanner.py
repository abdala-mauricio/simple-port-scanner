import socket
from datetime import datetime

# Portas comuns para verificação inicial
PORTAS_COMUNS = [21, 22, 23, 25, 53, 80, 110, 139, 443, 445, 3306, 3389, 8080]

def obter_banner(sock):
    try:
        return sock.recv(1024).decode(errors="ignore").strip()
    except:
        return "Banner não disponível"

def escanear_alvo(alvo):
    try:
        ip = socket.gethostbyname(alvo)
    except socket.gaierror:
        print(f"[!] Não foi possível resolver o host: {alvo}")
        return

    print("-" * 50)
    print(f"Iniciando scan em: {alvo} ({ip})")
    print(f"Horário de início: {datetime.now().strftime('%H:%M:%S')}")
    print("-" * 50)

    for porta in PORTAS_COMUNS:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1.0)
        resultado = sock.connect_ex((ip, porta))

        if resultado == 0:
            banner = obter_banner(sock)
            print(f"[+] Porta {porta} ABERTA | Info: {banner}")
        sock.close()

    print("-" * 50)
    print("Scan finalizado.")

if __name__ == "__main__":
    print("=== Simple Port Scanner (Uso Educacional) ===")
    alvo_usuario = input("Digite o IP ou domínio autorizado (ex: scanme.nmap.org): ")
    escanear_alvo(alvo_usuario)
