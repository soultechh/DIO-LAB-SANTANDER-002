# DIO-LAB-SANTANDER-002
Estudo técnico e documentação defensiva sobre Ransomware, Keylogger e estratégias de proteção (Desafio DIO).

# Estudo de Ameaças (Ransomware e Keylogger) e Estratégias de Defesa

Projeto desenvolvido para o desafio da **DIO**, focado em compreender os mecanismos de funcionamento de ameaças como **Ransomware** e **Keylogger**, mapear seus indicadores de comprometimento (IoCs) e documentar controles técnicos e organizacionais de prevenção, detecção e resposta.

> **Aviso Ético:** Todo o estudo, análise de comportamento e documentação deste repositório tem finalidade estritamente educacional e defensiva, realizado em ambiente virtualizado e isolado.

---

## 1. Preparação do Ambiente de Estudo

* **Isolamento:** Testes e estudos conduzidos exclusivamente em máquina virtual (VirtualBox — Kali Linux) com **Snapshot limpo (`Limpo`)** criado previamente e pasta isolada (`~/lab-defesa/arquivos_teste`) contendo apenas arquivos fictícios (`relatorio.txt` e `clientes.txt`).
* **Ambiente Python (`venv`):** Criação e ativação de ambiente virtual isolado (`.venv`) para instalar bibliotecas sem alterar o Python do sistema operacional (`which python3` apontando para `.venv/bin/python3`).
* **Baseline de Integridade (FIM):** Geração prévia das assinaturas criptográficas SHA-256 (`sha256sum arquivos_teste/* > baseline_hashes.txt`) para permitir a detecção imediata de qualquer alteração não autorizada nos arquivos.

![01-ambiente-venv-hashes.png](imagens/01-ambiente-venv-hashes.png)

---

## 2. Análise Conceitual e Prática — Criptografia Simétrica e Detecção de Ransomware

### Como a ameaça opera
* **Criptografia de arquivos:** Um ransomware busca arquivos específicos e aplica criptografia para torná-los inacessíveis (em simulações educacionais, geralmente criptografia simétrica com AES/Fernet; em ataques reais, combina-se criptografia simétrica com assimétrica para proteger a chave).
* **Nota de resgate:** Após indisponibilizar os dados, exibe ou grava uma mensagem exigindo pagamento pela chave.
* **Mapeamento MITRE ATT&CK:** `T1486` (*Data Encrypted for Impact*).

### Experimentos Defensivos Executados no Lab
1. **Demonstração de criptografia simétrica (`demo_cripto.py`):** Utilização da biblioteca `cryptography` (`Fernet`) em memória para gerar uma chave simétrica única, cifrar um dado fictício (`gAAAAA...`) e recuperá-lo apenas com a chave correspondente — comprovando na prática que, sem a chave, não há recuperação sem backup.
2. **Validação de Integridade (FIM — Blue Team):** Execução de `sha256sum -c baseline_hashes.txt` antes e após uma alteração simulada em `arquivos_teste/relatorio.txt`. O sistema detectou imediatamente a adulteração (`FAILED` — *1 computed checksum did NOT match*).

### Lição de Resiliência (Backup 3-2-1-1-0)
* Um backup salvo apenas em pasta compartilhada na mesma rede pode ser criptografado ou apagado durante a movimentação lateral de um ransomware.
* A proteção efetiva exige a estratégia **3-2-1-1-0**: **3** cópias dos dados, em **2** mídias distintas, **1** cópia fora do local (*offsite*), **1** cópia **offline (*air-gapped*) ou imutável (WORM)** e **0** erros (testes periódicos de restauração).

![02-criptografia-fim.png](imagens/02-criptografia-fim.png)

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

### Experimentos Defensivos Executados no Lab (Blue Team)
1. **Auditoria de processos em segundo plano (`ps aux`):** Verificação de processos ativos no sistema (inclusive processos sem terminal/janela visível via flag `x`), confirmando ausência de scripts não autorizados em execução.
2. **Auditoria de conexões de rede (`sudo ss -tunap`):** Inspeção das conexões TCP/UDP ativas associadas aos respectivos PIDs/processos. No baseline limpo do laboratório, foram observadas apenas conexões legítimas do `NetworkManager` (UDP portas `68 → 67`, protocolo DHCP).
3. **Critério de resposta a incidentes (SOC):** Caso um interpretador de script (`python3`) aparecesse com conexão ativa na porta `587` (SMTP) para um IP externo desconhecido, a conduta correta seria conter/isolar o tráfego de saída no firewall, preservar evidências (PID, caminho do arquivo e IP de destino) e avaliar eventual exposição de dados pessoais (LGPD, Art. 48).

![03-monitoramento-processos-rede.png](imagens/03-monitoramento-processos-rede.png)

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
├── baseline_hashes.txt
├── scripts/
│   └── demo_cripto.py
└── imagens/
    ├── 01-ambiente-venv-hashes.png
    ├── 02-criptografia-fim.png
    └── 03-monitoramento-processos-rede.png
