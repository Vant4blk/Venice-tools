#!/usr/bin/env python3
"""build do painel: checa python, instala deps e gera .exe"""
import os, sys, subprocess, shutil, platform

MIN = (3, 9)
DEPS = ["requests", "websocket-client", "pynput", "Pillow", "pyinstaller"]
NOME = "venice-painel"


def runa(cmd, shell=False):
    print(f"\n>>> {cmd}")
    return subprocess.run(cmd, shell=shell).returncode


def main():
    print("=" * 58)
    print(" venice painel // build")
    print("=" * 58)

    if sys.version_info < MIN:
        sys.exit(f"python {MIN[0]}.{MIN[1]}+ necessário (atual {platform.python_version()})")
    print(f"python {platform.python_version()} ok · {platform.system()}")

    if not os.path.exists("painel.py"):
        sys.exit("painel.py não está nesta pasta")

    print("\netapa 1/3 · dependências")
    for d in DEPS:
        if runa([sys.executable, "-m", "pip", "install", "--upgrade", d]) != 0:
            sys.exit(f"falhou instalando {d}")

    print("\netapa 2/3 · limpando builds anteriores")
    for pasta in ("build", "dist", "__pycache__"):
        shutil.rmtree(pasta, ignore_errors=True)

    print("\netapa 3/3 · compilando executável")
    cmd = [sys.executable, "-m", "PyInstaller", "--onefile", "--clean", "--noconfirm",
           "--name", NOME, "--collect-submodules", "pynput",
           "--collect-submodules", "websocket", "--hidden-import", "PIL.ImageGrab",
           "painel.py"]
    if runa(cmd) != 0:
        sys.exit("PyInstaller falhou — veja o log acima")

    ext = ".exe" if os.name == "nt" else ""
    saida = os.path.join("dist", NOME + ext)
    print("\n" + "=" * 58)
    print(f" pronto: {os.path.abspath(saida)}")
    print(f" tamanho: {os.path.getsize(saida) / 1048576:.1f} MB")
    print(" execute com duplo clique ou pelo terminal")
    print(" se o antivírus reclamar: restaure/exclua da quarentena e libere")
    print("=" * 58)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        sys.exit("\ninterrompido")
