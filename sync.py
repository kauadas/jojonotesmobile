
import subprocess
import tempfile
import shutil
from pathlib import Path
import sys

# Configurações
PROJECT = Path(__file__).parent / "src"

PACKAGE = "org.jojonotes.jojonotes"

REMOTE = (
    f"/sdcard/Android/data/{PACKAGE}/files/dev"
)

# Pastas que serão sincronizadas
MODULES = ["core", "UI", "Utils"]


def adb(*args):
    return subprocess.run(
        ["adb", *map(str, args)],
        check=True
    )


def main():
    # Verifica conexão
    result = subprocess.run(
        ["adb", "get-state"],
        capture_output=True,
        text=True
    )

    if result.returncode != 0:
        print("Celular não encontrado pelo ADB.")
        sys.exit(1)

    # Fecha o aplicativo
    adb("shell", "am", "force-stop", PACKAGE)

    with tempfile.TemporaryDirectory() as temp:
        temp = Path(temp)

        encontrados = []

        for name in MODULES:
            origem = PROJECT / name

            if not origem.is_dir():
                continue

            destino = temp / name

            shutil.copytree(
                origem,
                destino,
                ignore=shutil.ignore_patterns(
                    "__pycache__",
                    "*.pyc"
                )
            )

            encontrados.append(name)

        if not encontrados:
            print("Nenhuma pasta de módulos encontrada.")
            return

        # Cria destino no celular
        adb("shell", "mkdir", "-p", REMOTE)

        for name in encontrados:
            print(f"Enviando {name}...")

            # Remove versão anterior
            adb(
                "shell", "rm", "-rf",
                f"{REMOTE}/{name}"
            )

            # Envia versão atualizada
            adb(
                "push",
                temp / name,
                REMOTE + "/"
            )

    print("\nSincronização concluída!")

    # Abre novamente o aplicativo
    adb(
        "shell", "monkey",
        "-p", PACKAGE,
        "-c", "android.intent.category.LAUNCHER",
        "1"
    )

    print("Jojo Notes reiniciado!")


if __name__ == "__main__":
    main()
