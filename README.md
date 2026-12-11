# Laboratório de Malware Simulado com Python

> Projeto educacional de cibersegurança. Os exemplos são limitados a dados fictícios e operações locais, com foco em compreender o comportamento das ameaças e estudar formas de defesa.

## Objetivo

Este repositório documenta dois experimentos controlados:

- **Ransomware simulado:** cria arquivos de teste, criptografa cópias com Fernet e demonstra a recuperação dos dados e uma nota de resgate fictícia.
- **Keylogger simulado:** registra somente texto digitado voluntariamente no próprio terminal e gera um arquivo de e-mail `.eml` local para representar, sem transmissão, a etapa de comunicação/exfiltração.

Nenhum dos scripts monitora o teclado do sistema, opera em diretórios externos ao laboratório, oculta sua execução ou envia informações pela rede.

## Estrutura

```text
.
├── ransomware_simulado.py
├── keylogger_simulado.py
├── requirements.txt
├── docs/
│   └── defesa_e_reflexao.md
├── images/
│   └── README.md
└── laboratorio/
    ├── arquivos_teste/
    ├── evidencias/
    └── caixa_de_saida_simulada/
```

Os diretórios dentro de `laboratorio/` são criados automaticamente. Os arquivos gerados durante a execução são ignorados pelo Git para evitar publicar chaves ou dados de teste locais.

## Requisitos

- Python 3.10 ou superior.
- Dependência Python `cryptography`.

Instale as dependências em um ambiente virtual:

### Linux / macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

### Windows (PowerShell)

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## Experimento 1: ransomware simulado

Execute:

```bash
python ransomware_simulado.py
```

No menu, escolha:

1. Criar os arquivos fictícios de teste.
2. Criptografar os arquivos de teste.
3. Recuperar cópias descriptografadas.
4. Sair.

O programa utiliza a biblioteca Fernet da dependência `cryptography`. A chave é criada localmente em `laboratorio/chave_teste.key`. A nota fictícia fica em `laboratorio/AVISO_RESGATE_SIMULADO.txt`.

**Proteções do experimento:**

- Só são considerados os dois nomes de arquivo de teste definidos no código.
- O escopo é fixo em `laboratorio/arquivos_teste/`.
- Os arquivos originais não são apagados nem sobrescritos.
- Os arquivos criptografados também são mantidos após a recuperação.
- O programa não possui rotina de propagação, persistência, evasão ou comunicação de rede.

A chave é necessária para a recuperação. Preserve-a durante o experimento. Se ela for perdida, os arquivos `.enc` não poderão ser recuperados por este exemplo.

## Experimento 2: keylogger simulado

Execute:

```bash
python keylogger_simulado.py
```

Digite frases fictícias no terminal e finalize com `/sair`. O programa grava as entradas voluntárias em:

```text
laboratorio/evidencias/entradas_manuais.txt
```

Em seguida, cria uma mensagem simulada em:

```text
laboratorio/caixa_de_saida_simulada/relatorio_teclas.eml
```

O arquivo pode ser aberto em um cliente de e-mail compatível para inspecionar o formato da mensagem. **Ele não é enviado.** O endereço usa o domínio reservado `.invalid`, e o script não usa SMTP, APIs ou qualquer conexão de rede.

O uso de `pynput` para capturar teclas globalmente e a implementação de furtividade foram deliberadamente substituídos por entrada manual e observável. Isso permite estudar o conceito de registro de dados sem monitorar outras aplicações ou pessoas.

## Análise e defesa

A reflexão sobre sinais de comprometimento, prevenção e resposta está em [docs/defesa_e_reflexao.md](docs/defesa_e_reflexao.md).

Entre as medidas abordadas estão:

- Atualizações de sistema e aplicativos.
- Antivírus/EDR e firewall.
- Backups offline ou imutáveis e testes de restauração.
- Princípio do menor privilégio.
- MFA e proteção de credenciais.
- Treinamento contra phishing e anexos inesperados.
- Isolamento de arquivos suspeitos em sandbox apropriada.

## Limpeza do laboratório

Depois de concluir os testes, feche os scripts e remova manualmente a pasta `laboratorio/` caso não precise mais das evidências. Ela contém somente artefatos locais gerados para este exercício.

## Limitações e responsabilidade

Este repositório é uma demonstração didática, não uma ferramenta de segurança nem um malware funcional. Não use técnicas de captura de entrada ou criptografia de arquivos contra sistemas, contas ou dados de terceiros. Faça os experimentos somente em ambiente próprio e autorizado.

## Referências

- [Python — documentação oficial](https://docs.python.org/3/)
- [Cryptography — Fernet](https://cryptography.io/en/latest/fernet/)
- [CISA — Stop Ransomware](https://www.cisa.gov/stopransomware)
- [GitHub — documentação](https://docs.github.com/)

---

**Autor:** Diego Bianchini da Silva  
**Projeto:** Desafio prático de Cibersegurança com Python
