# Simple Port Scanner & Banner Grabber

Ferramenta de linha de comando desenvolvida em Python para identificar portas TCP abertas e coletar banners de serviços em ambientes autorizados.

## Demonstração
<img width="1472" height="747" alt="Captura de tela 2026-11-27 160149" src="https://github.com/user-attachments/assets/eb0570d9-1e49-4799-92e4-b05437699add" />



## Objetivo do Projeto
Consolidar conhecimentos fundamentais de **Redes de Computadores (TCP/IP, Three-Way Handshake)** e **Programação em Python** aplicados à fase de reconhecimento (Recon) em Segurança Ofensiva.

## Tecnologias Utilizadas
- Python 3
- Biblioteca nativa `socket`

## Como executar
1. Clone este repositório:
   ```bash
   git clone https://github.com
   ```
2. Acesse a pasta e execute o script:
   ```bash
   cd simple-port-scanner
   python scanner.py
   ```
3. Informe um alvo autorizado para testes (ex.: `scanme.nmap.org`).

## O que eu aprendi construindo este projeto
- Como funciona a conexão TCP via sockets em Python.
- Importância de definir `timeout` para evitar travamentos em portas filtradas.
- Como identificar serviços ativos através de *Banner Grabbing*.

## Aviso Legal
Este projeto foi desenvolvido estritamente para fins educacionais e estudo de segurança da informação. Não utilize em sistemas ou redes sem autorização prévia.
