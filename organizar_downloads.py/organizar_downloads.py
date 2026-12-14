"""Organiza os arquivos de uma pasta em subpastas por extensão."""
import shutil
import sys
from pathlib import Path


def organizar(pasta: Path) -> None:
    if not pasta.is_dir():
        print(f"Pasta não encontrada: {pasta}")
        return
    movidos = 0
    for arquivo in pasta.iterdir():
        if arquivo.is_file():
            destino = pasta / (arquivo.suffix.lower().lstrip(".") or "sem-extensao")
            destino.mkdir(exist_ok=True)
            shutil.move(str(arquivo), destino / arquivo.name)
            movidos += 1
    print(f"{movidos} arquivo(s) organizado(s) em {pasta}")


if __name__ == "__main__":
    alvo = Path(sys.argv[1]).expanduser() if len(sys.argv) > 1 else Path.home() / "Downloads"
    organizar(alvo)
