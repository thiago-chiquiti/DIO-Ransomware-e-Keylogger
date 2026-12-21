# Medidas de prevenção, detecção e resposta

## 1. Ransomware

**Prevenção**
- Manter sistema operacional e aplicações atualizados.
- Aplicar princípio do menor privilégio e restringir permissões de escrita.
- Manter backups offline ou imutáveis, com testes periódicos de restauração.
- Filtrar anexos e links suspeitos; bloquear macros não necessárias.
- Usar proteção de endpoint (antivírus/EDR) e firewall.

**Detecção**
- Alertar para alterações em massa de arquivos e criação incomum de extensões.
- Monitorar processos desconhecidos, uso atípico de criptografia e acessos a compartilhamentos.
- Centralizar logs e correlacionar eventos em uma solução SIEM, quando disponível.

**Resposta**
1. Isolar o dispositivo afetado da rede, sem desligá-lo automaticamente se a equipe precisar preservar evidências.
2. Acionar a equipe responsável e registrar horários, alertas e sistemas envolvidos.
3. Preservar evidências e investigar o vetor inicial.
4. Erradicar a causa, redefinir credenciais potencialmente expostas e corrigir vulnerabilidades.
5. Restaurar a partir de backups verificados e monitorar recorrência.

## 2. Keylogger e captura de entrada

**Prevenção**
- Instalar programas somente de fontes confiáveis.
- Manter proteção de endpoint e sistema atualizados.
- Evitar trabalhar com privilégios administrativos.
- Usar autenticação multifator e gerenciadores de senhas.
- Restringir execução de scripts e aplicações por política corporativa.

**Detecção**
- Investigar processos desconhecidos que acessam dispositivos de entrada ou arquivos de log.
- Monitorar inicialização automática, tarefas agendadas e conexões de rede inesperadas.
- Analisar alertas do EDR/antivírus e revisar eventos de autenticação.

**Resposta**
- Isolar o endpoint quando houver suspeita consistente.
- Encerrar a atividade maliciosa conforme procedimento de resposta e preservar evidências.
- A partir de um dispositivo confiável, alterar senhas possivelmente comprometidas e revogar sessões.
- Verificar persistência, escopo do incidente e possíveis dados expostos.

## 3. Papel dos controles

| Controle | Contribuição |
|---|---|
| Antivírus/EDR | Identifica padrões maliciosos, comportamentos anômalos e scripts suspeitos. |
| Firewall | Restringe tráfego de entrada e saída conforme política. |
| Sandboxing | Permite analisar arquivos e comportamentos em ambiente isolado. |
| Backup | Permite recuperar dados após perda ou criptografia maliciosa. |
| Conscientização | Reduz riscos de phishing, anexos perigosos e engenharia social. |
| Menor privilégio | Limita o impacto de uma conta ou processo comprometido. |

## 4. Reflexão

O ransomware afeta principalmente a disponibilidade e pode também comprometer a confidencialidade quando há roubo de dados. Um keylogger ameaça a confidencialidade ao registrar informações digitadas. A defesa eficaz não depende de uma única ferramenta: exige controles em camadas, atualização contínua, monitoramento, treinamento e um plano de resposta testado.

## 5. Limitações do laboratório

A demonstração de teclado registra apenas texto digitado voluntariamente no terminal. Ela não usa hooks globais, não opera furtivamente e não transmite dados. A simulação de ransomware preserva os arquivos originais e opera somente em uma pasta de teste dedicada.
