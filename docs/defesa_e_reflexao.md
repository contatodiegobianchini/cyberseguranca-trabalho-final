# Reflexão: ameaças simuladas e estratégias de defesa

## 1. Ransomware

Ransomware é uma categoria de malware que impede o acesso a dados ou sistemas, frequentemente por meio de criptografia, e tenta extorquir a vítima em troca da suposta recuperação. A execução real pode envolver distribuição por phishing, exploração de vulnerabilidades, abuso de credenciais e movimentação dentro da rede.

### O que o experimento demonstra

O laboratório utiliza a Fernet para ilustrar criptografia autenticada e recuperação com uma chave. A demonstração é intencionalmente limitada:

- Os arquivos são fictícios e ficam em uma pasta exclusiva.
- Os nomes de arquivos processados são definidos no próprio código.
- A chave é armazenada localmente para permitir a recuperação.
- Os originais não são apagados.
- Não existe propagação, persistência, evasão ou comunicação externa.

A extensão `.enc` e a nota de resgate são indicadores didáticos, não evidências de uma infecção real.

### Sinais que podem merecer investigação

- Alterações inesperadas em grande quantidade de arquivos.
- Extensões desconhecidas surgindo em documentos.
- Notas de resgate em diretórios compartilhados.
- Alertas de comportamento suspeito do antivírus ou EDR.
- Aumento incomum de operações de leitura e gravação.
- Tentativas incomuns de acesso a compartilhamentos ou contas.

Um único sinal não confirma ransomware. A análise deve considerar contexto, telemetria e evidências coletadas.

## 2. Keylogger

Um keylogger é uma ferramenta que registra entradas de teclado. Dependendo da implementação, pode observar campos digitados, capturar credenciais e transmitir registros para terceiros. Esse comportamento representa risco à privacidade e à segurança das contas.

### O que o experimento demonstra

Para manter o exercício seguro, o script registra apenas texto digitado voluntariamente no próprio terminal. Depois, constrói um arquivo `.eml` em uma caixa de saída local.

A demonstração não instala hooks de teclado, não monitora outros programas, não tenta ocultar processos e não transmite dados. O arquivo local permite estudar a estrutura de uma mensagem sem criar um canal de exfiltração.

### Sinais que podem merecer investigação

- Processos desconhecidos com acesso incomum a entradas ou acessibilidade.
- Programas iniciando automaticamente sem justificativa.
- Extensões ou aplicativos instalados sem autorização.
- Conexões de rede inesperadas associadas a processos desconhecidos.
- Alertas de EDR relacionados a captura de entrada ou comportamento suspeito.

## 3. Prevenção e defesa

### Medidas técnicas

1. **Atualizações:** manter sistema operacional, navegadores e aplicações corrigidos.
2. **Antivírus e EDR:** manter proteção em tempo real ativa e investigar alertas, em vez de simplesmente ignorá-los.
3. **Firewall:** restringir conexões de entrada e saída conforme a necessidade.
4. **Backups:** manter cópias offline ou imutáveis, com credenciais separadas, e testar periodicamente a restauração.
5. **Menor privilégio:** evitar executar tarefas comuns com conta de administrador e limitar permissões de escrita.
6. **MFA:** habilitar autenticação multifator, especialmente para e-mail, VPN e serviços administrativos.
7. **Segmentação:** separar ambientes e limitar o acesso entre estações, servidores e backups.
8. **Controle de aplicações:** permitir apenas softwares aprovados quando a infraestrutura oferecer esse recurso.
9. **Monitoramento:** centralizar logs e investigar processos, alterações de arquivos e conexões fora do padrão.

### Medidas humanas e organizacionais

- Desconfiar de anexos, links e solicitações urgentes inesperadas.
- Confirmar solicitações financeiras ou de redefinição de senha por outro canal.
- Não reutilizar senhas e utilizar um gerenciador confiável.
- Reportar mensagens suspeitas ao time responsável.
- Treinar usuários com exemplos realistas e orientações claras, sem culpabilizar quem reporta um incidente.

## 4. Resposta inicial a um possível incidente

Em um ambiente real, a resposta deve seguir o plano da organização e ser conduzida por pessoas autorizadas. Em linhas gerais:

1. Acionar a equipe responsável e registrar horário, alertas e sistemas afetados.
2. Isolar o dispositivo da rede quando indicado pelo plano de resposta, evitando ações improvisadas que possam destruir evidências.
3. Preservar logs e evidências relevantes.
4. Identificar o alcance do incidente e possíveis credenciais comprometidas.
5. Erradicar a causa e restaurar dados a partir de backups verificados.
6. Redefinir credenciais e reforçar controles antes de reconectar os sistemas.
7. Documentar o ocorrido e aplicar melhorias.

Não se deve conectar backups indiscriminadamente a um ambiente que ainda possa estar comprometido.

## 5. Conclusão

Os dois exercícios ajudam a visualizar como a criptografia pode ser abusada para indisponibilizar dados e como a captura de entrada pode ameaçar a confidencialidade. Também demonstram que estudar uma ameaça não exige reproduzir suas capacidades mais perigosas: um ambiente isolado, dados fictícios e simulações locais permitem observar conceitos e discutir defesas sem monitorar terceiros ou transmitir informações.

## Referências para estudo

- [CISA — Stop Ransomware](https://www.cisa.gov/stopransomware)
- [CISA — Secure Our World](https://www.cisa.gov/secure-our-world)
- [Python — documentação oficial](https://docs.python.org/3/)
- [Cryptography — Fernet](https://cryptography.io/en/latest/fernet/)
- [OWASP — Logging Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html)
