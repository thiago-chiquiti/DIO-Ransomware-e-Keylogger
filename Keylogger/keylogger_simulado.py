"""
Demonstração de registro de texto digitado voluntariamente no terminal.
Não captura teclas globais, não monitora outros aplicativos e não envia dados.
"""
from pathlib import Path
from datetime import datetime

LOG_FILE = Path(__file__).resolve().parent / "registro_simulado.txt"

def main():
    print("=== Registrador de entrada voluntária (simulação) ===")
    print("Digite somente texto fictício. O conteúdo será gravado em um arquivo local.")
    print("Digite 'sair' para encerrar.\n")

    while True:
        entrada = input("Texto de teste: ")
        if entrada.strip().lower() == "sair":
            print("Encerrado.")
            break
        registro = f"[{datetime.now().isoformat(timespec='seconds')}] {entrada}\n"
        with LOG_FILE.open("a", encoding="utf-8") as arquivo:
            arquivo.write(registro)
        print("[+] Entrada de teste registrada localmente.")

    print(f"Arquivo de demonstração: {LOG_FILE}")

if __name__ == "__main__":
    main()
