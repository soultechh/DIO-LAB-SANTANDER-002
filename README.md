# DIO-LAB-SANTANDER-002
Estudo técnico e documentação defensiva sobre Ransomware, Keylogger e estratégias de proteção (Desafio DIO).

# Estudo de Ameaças (Ransomware e Keylogger) e Estratégias de Defesa

Projeto desenvolvido para o desafio da **DIO**, focado em compreender os mecanismos de funcionamento de ameaças como **Ransomware** e **Keylogger**, mapear seus indicadores de comprometimento (IoCs) e documentar controles técnicos e organizacionais de prevenção, detecção e resposta.

> **Aviso Ético:** Todo o estudo, análise de comportamento e documentação deste repositório tem finalidade estritamente educacional e defensiva, realizado em ambiente virtualizado e isolado.

---

## 1. Preparação do Ambiente de Estudo

* **Isolamento:** Testes e estudos conduzidos exclusivamente em máquina virtual (VirtualBox) com **Snapshot limpo** criado previamente e sem acesso a arquivos pessoais ou redes corporativas.
* **Ambiente Python:** Uso de ambiente isolado (`venv`) para manter dependências separadas do sistema operacional.

---

## 2. Análise Conceitual — Ransomware

### Como a ameaça opera
* **Criptografia de arquivos:** Um ransomware busca arquivos específicos em diretórios do usuário e aplica algoritmos criptográficos (em simulações educacionais, geralmente criptografia simétrica como AES/Fernet; em ataques reais, costuma-se combinar criptografia simétrica para velocidade com assimétrica para proteger a chave).
* **Nota de resgate:** Após indisponibilizar os dados, exibe ou cria um arquivo de texto exigindo pagamento pela chave de descriptografia.
* **Mapeamento MITRE ATT&CK:** `T1486` (*Data Encrypted for Impact*).

### Sinais de Detecção (Blue Team / SOC)
* Alteração ou renomeação em massa de arquivos em um curto intervalo de tempo (pico anormal de I/O em disco).
* Criação repentina de arquivos de aviso em múltiplos diretórios.
* Processos desconhecidos acessando pastas sensíveis do usuário (`Documentos`, `Desktop`, compartilhamentos de rede).

> *Espaço para registrar observações e aprendizados práticos das aulas de Ransomware.*

---

## 3. Análise Conceitual — Keylogger e Exfiltração de Dados

### Como a ameaça opera
* **Captura de entrada:** Intercepta eventos do teclado no sistema operacional para registrar senhas, mensagens e informações digitadas pelo usuário.
* **Evasão e ocultação:** Tenta rodar em segundo plano sem janelas visíveis para evitar suspeita imediata.
* **Exfiltração:** Envia os registros coletados para fora do ambiente (por exemplo, via protocolo SMTP/e-mail ou requisições HTTP).
* **Mapeamento MITRE ATT&CK:** `T1056.001` (*Input Capture: Keylogging*) e `T1048` (*Exfiltration Over Alternative Protocol*).

### Sinais de Detecção (Blue Team / SOC)
* Monitoramento de processos sem janela visível capturando eventos de entrada do sistema (*hooks* de teclado).
* Conexões de saída inesperadas para servidores de e-mail (portas `587`, `465`, `25`) originadas por processos não autorizados (como interpretadores de script).
* Criação de arquivos ocultos ou temporários com crescimento contínuo de tamanho.

> *Espaço para registrar observações e aprendizados práticos das aulas de Keylogger.*

---

## 4. Estratégias de Defesa, Mitigação e Resposta

| Camada de Defesa | Controles Recomendados | O que mitiga |
| :--- | :--- | :--- |
| **Endpoint (EDR / Antivírus)** | Proteção comportamental, bloqueio de acesso controlado a pastas (*Controlled Folder Access*) e detecção de *hooks* de teclado. | Interrompe criptografia em massa e processos suspeitos em tempo real. |
| **Rede (Firewall / Proxy)** | Filtragem de tráfego de saída (*egress filtering*), bloqueio de portas SMTP diretas para estações de trabalho e inspeção DNS. | Impede a exfiltração de dados capturados e comunicação com servidores externos. |
| **Sandboxing e Privilégios** | Execução de arquivos desconhecidos em *sandbox*, remoção de privilégios de administrador local e *Application Allowlisting*. | Reduz o raio de impacto caso um arquivo malicioso seja executado. |
| **Resiliência (Backup)** | Estratégia **3-2-1** com ao menos uma cópia **offline/imutável** e testes periódicos de restauração. | Garante recuperação sem pagamento de resgate em caso de ransomware. |
| **Fator Humano** | Treinamentos contínuos contra *phishing*, uso de **MFA** e gerenciadores de senhas (que evitam digitação manual repetitiva). | Reduz a porta de entrada mais comum de malwares (engenharia social). |

### Visão Executiva e LGPD (Lei nº 13.709/2018)
* **Ransomware e Keylogger** comprometem diretamente a **disponibilidade** e a **confidencialidade** de dados pessoais.
* A ausência de backups seguros, EDR e controles de saída viola o dever de segurança previsto no **Art. 46 da LGPD**.
* Em caso de exfiltração de dados ou indisponibilidade relevante envolvendo dados pessoais, o incidente pode exigir comunicação formal à **ANPD** e aos titulares afetados (**Art. 48 da LGPD**), além da ativação do Plano de Resposta a Incidentes.

---

## 5. Estrutura do Repositório

```text
.
├── README.md
└── images/
