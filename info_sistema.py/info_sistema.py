"""Mostra informações básicas do sistema, útil no primeiro diagnóstico."""
import platform
import shutil


def main() -> None:
    print("=== Informações do sistema ===")
    print(f"Sistema operacional : {platform.system()} {platform.release()}")
    print(f"Versão              : {platform.version()}")
    print(f"Arquitetura         : {platform.machine()}")
    print(f"Processador         : {platform.processor() or 'não identificado'}")
    print(f"Nome da máquina     : {platform.node()}")
    print(f"Python              : {platform.python_version()}")

    total, usado, livre = shutil.disk_usage("/")
    gb = 1024 ** 3
    print(f"Disco (/)           : {livre / gb:.1f} GB livres de {total / gb:.1f} GB")


if __name__ == "__main__":
    main()
