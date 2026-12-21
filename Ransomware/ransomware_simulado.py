"""
Ransomware simulado, não destrutivo.
Cria exemplos locais e gera cópias criptografadas; preserva os originais.
Escopo fixo: somente ransomware/arquivos_teste.
"""
from pathlib import Path
import argparse
from cryptography.fernet import Fernet, InvalidToken

BASE_DIR = Path(__file__).resolve().parent
TEST_DIR = BASE_DIR / "arquivos_teste"
KEY_FILE = BASE_DIR / "lab.key"
NOTE_FILE = TEST_DIR / "LEIA-ME-RESGATE.txt"

def preparar_arquivos():
    TEST_DIR.mkdir(exist_ok=True)
    exemplos = {
        "documento_exemplo.txt": "Documento fictício para o laboratório de cibersegurança.\n",
        "anotacoes_exemplo.txt": "Nenhum dado real deve ser utilizado neste exercício.\n",
    }
    for nome, conteudo in exemplos.items():
        caminho = TEST_DIR / nome
        if not caminho.exists():
            caminho.write_text(conteudo, encoding="utf-8")

def carregar_ou_criar_chave():
    if KEY_FILE.exists():
        return KEY_FILE.read_bytes()
    chave = Fernet.generate_key()
    KEY_FILE.write_bytes(chave)
    print(f"[+] Chave criada em: {KEY_FILE}")
    print("[!] Mantenha essa chave privada; ela é necessária para descriptografar.")
    return chave

def criptografar():
    preparar_arquivos()
    fernet = Fernet(carregar_ou_criar_chave())
    arquivos = [p for p in TEST_DIR.glob("*.txt") if p.name != NOTE_FILE.name]
    if not arquivos:
        print("[i] Nenhum arquivo de teste encontrado.")
        return
    for arquivo in arquivos:
        destino = arquivo.with_suffix(arquivo.suffix + ".locked")
        if destino.exists():
            print(f"[i] Já existe, ignorando: {destino.name}")
            continue
        destino.write_bytes(fernet.encrypt(arquivo.read_bytes()))
        print(f"[+] Cópia criptografada criada: {destino.name}")
    NOTE_FILE.write_text(
        "SIMULAÇÃO EDUCACIONAL — NÃO É UM PEDIDO REAL DE RESGATE\n\n"
        "Seus arquivos de teste possuem cópias criptografadas com finalidade didática.\n"
        "Os originais foram preservados. Execute o script com --decrypt para restaurar\n"
        "cópias legíveis. Nenhum pagamento ou contato externo é solicitado.\n",
        encoding="utf-8",
    )
    print(f"[+] Mensagem cenográfica criada: {NOTE_FILE.name}")

def descriptografar():
    if not KEY_FILE.exists():
        print("[!] Chave não encontrada. Execute primeiro a simulação de criptografia.")
        return
    fernet = Fernet(KEY_FILE.read_bytes())
    arquivos = list(TEST_DIR.glob("*.txt.locked"))
    if not arquivos:
        print("[i] Nenhuma cópia .locked encontrada.")
        return
    for arquivo in arquivos:
        try:
            conteudo = fernet.decrypt(arquivo.read_bytes())
        except InvalidToken:
            print(f"[!] Não foi possível descriptografar: {arquivo.name}")
            continue
        destino = arquivo.with_name(arquivo.name.removesuffix(".locked") + ".restaurado.txt")
        destino.write_bytes(conteudo)
        print(f"[+] Arquivo restaurado: {destino.name}")
    print("[+] Simulação concluída. Os originais e as cópias .locked foram preservados.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Laboratório local de ransomware simulado.")
    parser.add_argument("--decrypt", action="store_true", help="Descriptografa as cópias .locked.")
    args = parser.parse_args()
    descriptografar() if args.decrypt else criptografar()
