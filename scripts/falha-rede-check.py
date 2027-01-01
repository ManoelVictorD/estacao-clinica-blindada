"""Injecao de falha de rede: simula latencia, corte e recusa locais.

Sobe servidores descartaveis em 127.0.0.1 e prova que o cliente com
timeout declarado falha alto e nomeado em cada cenario, nunca trava
nem finge sucesso: latencia acima do timeout, conexao cortada no meio
da resposta e porta fechada com recusa imediata.
"""
import http.server
import socket
import sys
import threading
import time
import urllib.error
import urllib.request


class Lento(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        time.sleep(2)
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"tarde demais")

    def log_message(self, *args):
        pass


class Cortante(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        self.connection.close()

    def log_message(self, *args):
        pass


def servir(manipulador):
    servidor = http.server.ThreadingHTTPServer(("127.0.0.1", 0), manipulador)
    threading.Thread(target=servidor.serve_forever, daemon=True).start()
    return servidor, servidor.server_address[1]


def buscar(porta, timeout):
    abridor = urllib.request.OpenerDirector()
    abridor.add_handler(urllib.request.HTTPHandler())
    pedido = urllib.request.Request(f"http://127.0.0.1:{porta}/")
    with abridor.open(pedido, timeout=timeout) as resposta:
        return resposta.read()


def espera_falha(nome, porta, timeout):
    inicio = time.perf_counter()
    try:
        buscar(porta, timeout)
    except (OSError, urllib.error.URLError) as erro:
        decorrido = time.perf_counter() - inicio
        print(f"ok {nome}: falha nomeada {type(erro).__name__} "
              f"em {decorrido:.2f}s")
        return
    raise AssertionError(f"{nome}: sucesso indevido sob falha injetada")


def main() -> int:
    lento, porta_lenta = servir(Lento)
    cortante, porta_corte = servir(Cortante)
    # Porta fechada: abre e fecha para garantir recusa.
    sonda = socket.socket()
    sonda.bind(("127.0.0.1", 0))
    porta_fechada = sonda.getsockname()[1]
    sonda.close()
    try:
        espera_falha("latencia acima do timeout", porta_lenta, timeout=0.3)
        espera_falha("corte de conexao", porta_corte, timeout=2)
        espera_falha("recusa em porta fechada", porta_fechada, timeout=2)
    finally:
        lento.shutdown()
        cortante.shutdown()
    print("falha de rede ok: latencia, corte e recusa falham alto e nomeado")
    return 0


if __name__ == "__main__":
    sys.exit(main())
