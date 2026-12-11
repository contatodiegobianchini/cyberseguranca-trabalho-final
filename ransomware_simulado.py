"""Ransomware simulado para laboratório educacional.

O script trabalha exclusivamente com dois arquivos fictícios dentro de
laboratorio/arquivos_teste/. Os originais e os arquivos criptografados são
preservados. Nenhum dado é enviado pela rede.
"""

from pathlib import Path

from cryptography.fernet import Fernet, InvalidToken

ROOT_DIR = Path(__file__).resolve().parent
LAB_DIR = ROOT_DIR / "laboratorio"
TEST_DIR = LAB_DIR / "arquivos_teste"
KEY_FILE = LAB_DIR / "chave_teste.key"
NOTE_FILE = LAB_DIR / "AVISO_RESGATE_SIMULADO.txt"

SAMPLE_FILES = {
    "documento_teste_1.txt": (
        "ARQUIVO FICTICIO 1\n"
        "Este conteúdo foi criado automaticamente para o laboratório.\n"
        "Não inclua informações pessoais ou dados reais neste exercício.\n"
    ),
    "documento_teste_2.txt": (
        "ARQUIVO FICTICIO 2\n"
        "A finalidade deste arquivo é demonstrar criptografia e recuperação.\n"
    ),
}


def validar_ambiente_local() -> None:
    """Impede que diretórios ou arquivos do laboratório sejam links simbólicos."""
    fixed_paths = [LAB_DIR, TEST_DIR, KEY_FILE, NOTE_FILE]

    for filename in SAMPLE_FILES:
        original = TEST_DIR / filename
        encrypted = TEST_DIR / f"{filename}.enc"
        original_path = Path(filename)
        recovered = TEST_DIR / f"{original_path.stem}_recuperado{original_path.suffix}"
        fixed_paths.extend((original, encrypted, recovered))

    for path in fixed_paths:
        if path.is_symlink():
            raise RuntimeError(
                f"Link simbólico detectado em {path}. "
                "O laboratório foi interrompido para evitar acesso fora da pasta de teste."
            )

    LAB_DIR.mkdir(parents=True, exist_ok=True)
    TEST_DIR.mkdir(parents=True, exist_ok=True)


def preparar_arquivos_teste() -> None:
    """Cria apenas os arquivos fictícios previstos, sem sobrescrever existentes."""
    validar_ambiente_local()

    for filename, content in SAMPLE_FILES.items():
        path = TEST_DIR / filename
        if not path.exists():
            path.write_text(content, encoding="utf-8")

    print(f"Arquivos de teste disponíveis em: {TEST_DIR}")


def carregar_ou_criar_chave() -> bytes:
    """Carrega ou cria a chave local utilizada somente neste laboratório."""
    validar_ambiente_local()

    if KEY_FILE.exists():
        key = KEY_FILE.read_bytes()
        # Instanciar Fernet valida o formato da chave antes de usá-la.
        Fernet(key)
        return key

    key = Fernet.generate_key()
    KEY_FILE.write_bytes(key)
    print(f"Chave de teste criada em: {KEY_FILE}")
    print("Não compartilhe essa chave: ela é necessária para recuperar os dados.")
    return key


def caminho_de_teste_seguro(path: Path) -> bool:
    """Aceita somente arquivos regulares diretamente na pasta fixa de teste."""
    try:
        return (
            not path.is_symlink()
            and not TEST_DIR.is_symlink()
            and path.resolve().parent == TEST_DIR.resolve()
        )
    except OSError:
        return False


def criptografar_arquivos() -> None:
    """Criptografa os arquivos fictícios definidos em SAMPLE_FILES."""
    preparar_arquivos_teste()
    cipher = Fernet(carregar_ou_criar_chave())
    quantidade = 0

    for filename in SAMPLE_FILES:
        source = TEST_DIR / filename
        encrypted = TEST_DIR / f"{filename}.enc"

        if not source.is_file() or not caminho_de_teste_seguro(source):
            print(f"[IGNORADO] Arquivo de teste indisponível: {filename}")
            continue

        if encrypted.exists():
            print(f"[IGNORADO] Já existe uma cópia criptografada: {encrypted.name}")
            continue

        encrypted.write_bytes(cipher.encrypt(source.read_bytes()))
        quantidade += 1
        print(f"[OK] Cópia criptografada criada: {encrypted.name}")

    NOTE_FILE.write_text(
        "AVISO DE RESGATE — SIMULAÇÃO EDUCACIONAL\n\n"
        "Este arquivo é fictício e foi criado por um exercício de laboratório.\n"
        "Nenhum resgate é solicitado e nenhum arquivo original foi removido.\n"
        "Use a opção de recuperação do script para gerar cópias descriptografadas.\n",
        encoding="utf-8",
    )

    print(f"Concluído. Cópias novas criptografadas: {quantidade}.")
    print(f"Nota fictícia criada em: {NOTE_FILE}")


def descriptografar_arquivos() -> None:
    """Recupera cópias dos arquivos de teste sem sobrescrever os originais."""
    validar_ambiente_local()

    if not KEY_FILE.is_file():
        print("Chave não encontrada. Execute primeiro a etapa de criptografia.")
        return

    try:
        cipher = Fernet(KEY_FILE.read_bytes())
    except (OSError, ValueError):
        print("A chave de teste está inválida ou não pôde ser lida.")
        return

    quantidade = 0

    for filename in SAMPLE_FILES:
        encrypted = TEST_DIR / f"{filename}.enc"
        original = Path(filename)
        recovered = TEST_DIR / f"{original.stem}_recuperado{original.suffix}"

        if not encrypted.is_file() or not caminho_de_teste_seguro(encrypted):
            continue

        if recovered.exists():
            print(f"[IGNORADO] A cópia recuperada já existe: {recovered.name}")
            continue

        try:
            recovered_data = cipher.decrypt(encrypted.read_bytes())
        except (InvalidToken, OSError):
            print(f"[ERRO] Não foi possível recuperar: {encrypted.name}")
            continue

        recovered.write_bytes(recovered_data)
        quantidade += 1
        print(f"[OK] Cópia recuperada: {recovered.name}")

    print(f"Concluído. Cópias recuperadas: {quantidade}.")
    print("Os arquivos originais e .enc foram preservados.")


def main() -> None:
    print("\n=== RANSOMWARE SIMULADO | LABORATÓRIO LOCAL ===")
    print("Somente arquivos fictícios. Nenhum arquivo original será apagado.")

    while True:
        print(
            "\n1 - Criar arquivos fictícios\n"
            "2 - Criptografar arquivos de teste\n"
            "3 - Recuperar cópias descriptografadas\n"
            "4 - Sair"
        )
        choice = input("Escolha uma opção: ").strip()

        try:
            if choice == "1":
                preparar_arquivos_teste()
            elif choice == "2":
                criptografar_arquivos()
            elif choice == "3":
                descriptografar_arquivos()
            elif choice == "4":
                print("Laboratório encerrado.")
                break
            else:
                print("Opção inválida. Escolha de 1 a 4.")
        except RuntimeError as error:
            print(f"[BLOQUEADO] {error}")


if __name__ == "__main__":
    main()
