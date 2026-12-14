"""Testa conectividade com um host, sem depender do comando ping."""
import socket
import sys
import time


def testar(host: str, porta: int = 53, tentativas: int = 4) -> None:
    print(f"Testando {host}:{porta} ...")
    for i in range(1, tentativas + 1):
        inicio = time.time()
        try:
            with socket.create_connection((host, porta), timeout=3):
                ms = (time.time() - inicio) * 1000
                print(f"  tentativa {i}: respondeu em {ms:.0f} ms")
        except OSError as erro:
            print(f"  tentativa {i}: sem resposta ({erro})")


if __name__ == "__main__":
    host = sys.argv[1] if len(sys.argv) > 1 else "8.8.8.8"
    testar(host)
