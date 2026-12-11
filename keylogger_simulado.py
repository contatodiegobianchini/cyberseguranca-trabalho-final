"""Registro de entrada manual para simular o conceito de keylogger.

Este programa NÃO captura teclas globalmente. Ele registra somente as linhas
que a pessoa decide digitar neste terminal. A mensagem .eml é salva localmente
e nunca é enviada por SMTP ou por qualquer outro serviço de rede.
"""

from datetime import datetime
from email.message import EmailMessage
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent
LAB_DIR = ROOT_DIR / "laboratorio"
EVIDENCE_DIR = LAB_DIR / "evidencias"
OUTBOX_DIR = LAB_DIR / "caixa_de_saida_simulada"
LOG_FILE = EVIDENCE_DIR / "entradas_manuais.txt"
EMAIL_FILE = OUTBOX_DIR / "relatorio_teclas.eml"


def validar_ambiente_local() -> None:
    """Cria as pastas previstas e recusa links simbólicos."""
    for path in (LAB_DIR, EVIDENCE_DIR, OUTBOX_DIR, LOG_FILE, EMAIL_FILE):
        if path.is_symlink():
            raise RuntimeError(
                f"Link simbólico detectado em {path}. "
                "A operação foi bloqueada para manter os dados no laboratório."
            )

    EVIDENCE_DIR.mkdir(parents=True, exist_ok=True)
    OUTBOX_DIR.mkdir(parents=True, exist_ok=True)


def registrar_entradas_manuais() -> int:
    """Registra somente o texto de teste digitado voluntariamente no terminal."""
    validar_ambiente_local()

    print("\n=== KEYLOGGER SIMULADO | ENTRADA MANUAL ===")
    print("Digite somente frases fictícias. Não informe senhas ou dados pessoais.")
    print("As entradas ficam em um arquivo local. Digite /sair para encerrar.\n")

    quantidade = 0

    with LOG_FILE.open("a", encoding="utf-8") as log:
        while True:
            try:
                line = input("Texto de teste: ")
            except (EOFError, KeyboardInterrupt):
                print("\nEntrada encerrada.")
                break

            if line.strip().lower() == "/sair":
                break

            timestamp = datetime.now().astimezone().isoformat(timespec="seconds")
            log.write(f"[{timestamp}] {line}\n")
            quantidade += 1

    print(f"Entradas registradas nesta sessão: {quantidade}")
    print(f"Arquivo local: {LOG_FILE}")
    return quantidade


def gerar_email_local_simulado() -> Path | None:
    """Gera um .eml local para demonstrar o formato, sem enviar a mensagem."""
    validar_ambiente_local()

    if not LOG_FILE.is_file():
        print("Nenhum registro local foi encontrado.")
        return None

    recorded_text = LOG_FILE.read_text(encoding="utf-8")

    message = EmailMessage()
    message["Subject"] = "[SIMULAÇÃO] Relatório de entradas manuais"
    message["From"] = "simulacao@localhost.invalid"
    message["To"] = "destinatario@localhost.invalid"
    message.set_content(
        "Esta é uma mensagem de e-mail FICTÍCIA, criada localmente para fins "
        "educacionais.\n"
        "Ela não foi enviada e não houve conexão com qualquer servidor.\n\n"
        "Entradas de teste digitadas voluntariamente no terminal:\n\n"
        f"{recorded_text}"
    )

    EMAIL_FILE.write_bytes(message.as_bytes())
    print(f"E-mail simulado salvo localmente em: {EMAIL_FILE}")
    print("Nenhuma mensagem foi enviada.")
    return EMAIL_FILE


def main() -> None:
    registrar_entradas_manuais()
    gerar_email_local_simulado()


if __name__ == "__main__":
    try:
        main()
    except RuntimeError as error:
        print(f"[BLOQUEADO] {error}")
