#!/usr/bin/env python3
"""Server locale per guardare e controllare il sito: python3 servi.py [cartella] [porta]   (di norma lo avvia tutto.py da solo)
Come «python3 -m http.server», ma con una coda di connessioni più larga: il server di Python ne accetta 5 alla volta e,
quando controlla.py apre una pagina con 90 immagini insieme, ne resetta alcune (ERR_CONNECTION_RESET) senza che il sito c'entri
Senza argomenti serve il sito di percorsi.py sulla porta 8861"""
import functools
import os
import sys
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)


class Silenzioso(SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


class Server(ThreadingHTTPServer):
    request_queue_size = 256
    daemon_threads = True


if __name__ == "__main__":
    if len(sys.argv) > 1:
        cartella = os.path.abspath(sys.argv[1])
    else:
        from percorsi import SITO
        cartella = SITO
    porta = int(sys.argv[2]) if len(sys.argv) > 2 else 8861
    Server(("127.0.0.1", porta), functools.partial(Silenzioso, directory=cartella)).serve_forever()
