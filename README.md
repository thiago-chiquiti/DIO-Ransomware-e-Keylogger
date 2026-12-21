# DIO-Ransomware-e-Keylogger
Repositório do projeto do curos de cyber segurança da DIO

(Este conteúdo foi criado com ajuda de IA pois estou fazendo faculdade e não tive tempo hábil para fazer tudo. Mas prometo que atualizarei tudo utilizando meu próprio conhecimento. Vários commits virão :] )

# Laboratório Educacional de Simulação de Malware em Python

**Projeto acadêmico de cibersegurança — ambiente local, controlado e não destrutivo.**

## 1. Objetivo

Demonstrar, de forma segura, conceitos associados a ransomware e keylogger, compreender os riscos para a confidencialidade e disponibilidade dos dados e registrar medidas de prevenção, detecção e resposta.

Este laboratório não contém mecanismos de persistência, ocultação, captura global de teclado ou exfiltração. Todas as atividades são explícitas e limitadas aos arquivos de teste e às entradas fornecidas voluntariamente no terminal.

## 2. Estrutura

```text
cybersecurity-malware-lab/
├── README.md
├── requirements.txt
├── ransomware/
│   ├── ransomware_simulado.py
│   └── arquivos_teste/
├── keylogger/
│   └── keylogger_simulado.py
├── defesa/
│   └── medidas_de_seguranca.md
└── images/
    └── evidencias/
```

## 3. Requisitos

- Python 3.9 ou superior
- Biblioteca `cryptography`

Instalação:

```bash
python -m pip install -r requirements.txt
```

## 4. Módulo de ransomware simulado

O script cria arquivos fictícios em `ransomware/arquivos_teste/`, gera uma chave local e produz cópias criptografadas com extensão `.locked`. Os arquivos originais são preservados para que o exercício seja reversível e não destrutivo.

Executar:

```bash
python ransomware/ransomware_simulado.py
```

Para descriptografar as cópias:

```bash
python ransomware/ransomware_simulado.py --decrypt
```

A chave é armazenada localmente em `ransomware/lab.key`. **Não a compartilhe nem a envie ao GitHub.** Sem essa chave, não será possível recuperar as cópias criptografadas. O script trabalha exclusivamente no diretório de testes definido nele.

A mensagem `LEIA-ME-RESGATE.txt` é uma mensagem cenográfica para fins didáticos; não há cobrança, comunicação externa ou bloqueio de outros arquivos.

## 5. Módulo de keylogger simulado

Executar:

```bash
python keylogger/keylogger_simulado.py
```

O programa solicita que o participante digite texto de teste no próprio terminal e registra somente essa entrada voluntária em `keylogger/registro_simulado.txt`. Para encerrar, digite `sair`.

Não há captura de teclas em outros aplicativos, execução em segundo plano, ocultação ou envio de dados pela rede. O objetivo é ilustrar por que entradas digitadas podem conter informações sensíveis e por que controles de endpoint são importantes.

## 6. Análise de segurança

Consulte [`defesa/medidas_de_seguranca.md`](defesa/medidas_de_seguranca.md) para prevenção, detecção, resposta a incidentes e limitações do experimento.

## 7. Evidências sugeridas

Adicione capturas de tela em `images/evidencias/`, por exemplo:

1. Instalação da dependência.
2. Execução do módulo de ransomware e arquivos `.locked` gerados.
3. Execução da descriptografia e arquivos restaurados.
4. Execução do registrador de entrada voluntária e conteúdo do arquivo de log.
5. Leitura das recomendações de defesa.

Não inclua chaves, senhas, dados pessoais ou informações reais nas capturas.

## 8. Conclusão

O experimento demonstra que a criptografia pode ser usada tanto para proteger dados quanto como parte de um ataque de ransomware quando aplicada sem autorização. Também demonstra, em escopo limitado, como informações digitadas podem ser registradas por um programa. A defesa exige controles em camadas: prevenção, menor privilégio, monitoramento, backups testados, conscientização e resposta estruturada.

## 9. Limitações

Este projeto é uma simulação educacional. Não realiza exploração de vulnerabilidades, propagação, persistência, evasão de antivírus, captura global de teclado, roubo de credenciais ou exfiltração. Os resultados não substituem testes profissionais de segurança.
