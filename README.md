# GuardAI — Agente Inteligente para Cibersegurança e AppSec

Projeto Final desenvolvido para o **Bootcamp Santander Cibersegurança do Zero à Prática (DIO — Módulo 06)**, construído a partir da arquitetura base do [`dio-agent`](https://github.com/digitalinnovationone/dio-agent).

---

## 🎯 Objetivo do Projeto

Especializar o agente base da DIO para atuar como **GuardAI**, um assistente de **AppSec (Application Security)** capaz de:
- Analisar código-fonte em busca de vulnerabilidades (OWASP Top 10, como SQL Injection, segredos hardcoded e falhas de controle de acesso);
- Explicar riscos com base na **Tríade CIA** (Confidencialidade, Integridade e Disponibilidade);
- Propor e validar correções seguras seguindo boas práticas de desenvolvimento.

---

## 📁 Customizações Implementadas

| Arquivo | Função no GuardAI |
| :--- | :--- |
| [`agent/persona.md`](agent/persona.md) | Persona especializada em **AppSec / Blue Team**, com formato estruturado de revisão (`Vulnerabilidade → Severidade/OWASP → Risco → Correção Segura`). |
| [`agent/knowledge/security-basics.md`](agent/knowledge/security-basics.md) | Base de conhecimento de fundamentos de segurança (Vulnerabilidade/Ameaça/Risco, Tríade CIA, OWASP Top 10 e Boas Práticas). |
| [`skills/security-code-review/SKILL.md`](skills/security-code-review/SKILL.md) | Extensão (skill) personalizada para revisão estática de segurança em código-fonte. |
| [`app.py`](app.py) | Exemplo prático executável demonstrando a mitigação de **SQL Injection** com *Prepared Statements* (`sqlite3` + validação de entrada). |

---

## ▶️ Validação Prática (`app.py`)

```bash
python3 app.py
```

Saída esperada:
```text
=== Teste 1: Consulta legítima ('alice') ===
Resultado: (2, 'alice', 'analyst')

=== Teste 2: Tentativa de SQL Injection ("' OR '1'='1") ===
Resultado: None

[OK] SQL Injection mitigada com sucesso via Prepared Statements!
```

---

## 🛠️ Arquitetura Base
Mantém toda a estrutura modular do `dio-agent` (`AGENTS.md`, `CLAUDE.md`, `agent/`, `skills/`, `docs/`), permitindo execução com **Hermes** ou qualquer cliente compatível com `AGENTS.md` / `SKILL.md`.
