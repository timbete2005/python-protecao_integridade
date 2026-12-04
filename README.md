# Desafio 2: Análise Conceitual de Ameaças de Captura/Sequestro de Dados e Estratégias de Defesa

> **Projeto Educacional — Bootcamp Santander Cibersegurança (DIO)**  
> **Nota de Escopo:** Seguindo a modalidade de documentação e defesa prevista no desafio, este projeto apresenta a análise conceitual de ameaças do tipo *ransomware* e *keylogger*, seu impacto na tríade CIA e implementações defensivas em Python (monitoramento de integridade de arquivos). Códigos funcionais de malware, criptografia maliciosa, captura de teclas ou exfiltração não são incluídos.

---

## 1. Objetivos de Aprendizagem
- Compreender conceitualmente como ameaças de sequestro de dados (*ransomware*) e captura de entradas (*keyloggers*) afetam sistemas e usuários.
- Mapear comportamentos de risco a categorias táticas de alto nível.
- Aplicar e documentar medidas de prevenção, detecção e resposta a incidentes.

---

## 2. Análise Conceitual das Ameaças

| Categoria de Ameaça | Comportamento Conceitual | Categoria Tática (Alto Nível) | Impacto na Tríade CIA |
| :--- | :--- | :--- | :--- |
| **Ransomware** | Alteração ou criptografia não autorizada de arquivos do usuário para impedir o acesso legítimo | Impacto (*Impact*) | Disponibilidade e Integridade |
| **Keylogger / Coleta** | Interceptação silenciosa de entradas do usuário ou credenciais para envio externo | Coleta (*Collection*) e Exfiltração (*Exfiltration*) | Confidencialidade |

### Vetores Comuns de Comprometimento
- **Engenharia Social e Phishing:** Anexos maliciosos, links falsos e macros não confiáveis.
- **Execução sem Restrições:** Contas com privilégios administrativos desnecessários e ausência de controle de execução de binários/scripts.
- **Ausência de Visibilidade de Saída:** Tráfego de saída (como conexões SMTP ou HTTP anômalas) sem inspeção ou bloqueio por política de firewall.

---

## 3. Estratégia de Defesa em Profundidade (*Defense in Depth*)

1. **Backups Imutáveis e Offline (Regra 3-2-1):**
   - Manter 3 cópias dos dados em 2 mídias distintas, sendo ao menos 1 fora do ambiente/offline para garantir recuperação sem dependência de terceiros.
2. **Proteção de Endpoint (EDR / Antivírus) e Monitoramento de Integridade:**
   - Detectar alterações em massa de arquivos, criação de processos anômalos e tentativas de acesso a APIs de entrada do sistema.
3. **Princípio do Menor Privilégio e Allowlisting:**
   - Operar usuários comuns sem privilégio de administrador e restringir a execução de scripts não assinados.
4. **Segmentação, Firewall de Saída (*Egress Filtering*) e Sandboxing:**
   - Bloquear conexões de saída não autorizadas (ex.: envio SMTP direto por estações de trabalho) e isolar arquivos suspeitos em *sandbox* antes da execução.
5. **Conscientização Contínua:**
   - Treinar usuários para reconhecer phishing, anexos suspeitos e solicitações urgentes de credenciais.

---

## 4. Artefato Defensivo Incluído
O script [`protecao_integridade.py`](./protecao_integridade.py) implementa um **Monitor de Integridade de Arquivos (FIM — *File Integrity Monitoring*)** em Python utilizando apenas a biblioteca padrão:
- Cria uma pasta de teste isolada (`dados_protegidos/`).
- Gera uma linha de base (*baseline*) criptográfica com hashes SHA-256.
- Verifica continuamente se algum arquivo foi adicionado, removido ou adulterado, alertando sobre violações de integridade.

### Como executar
```bash
python protecao_integridade.py
```

