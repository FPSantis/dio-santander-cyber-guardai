---
name: security-code-review
description: Realiza revisão estática de segurança (AppSec) em trechos ou arquivos de código, identificando vulnerabilidades OWASP, explicando o risco e propondo a correção segura.
---

# Skill: Revisão de Código Seguro (`security-code-review`)

Use esta skill sempre que o usuário pedir para analisar código, buscar vulnerabilidades, corrigir falhas de segurança ou aplicar boas práticas de AppSec.

## Procedimento

1. **Inspeção Estática:** leia o código buscando padrões inseguros:
   - Concatenação de strings em consultas SQL (`f"SELECT ... {user}"`, `+`)
   - Execução insegura de shell (`os.system`, `subprocess` com `shell=True` e entrada externa)
   - Segredos/credenciais hardcoded (`API_KEY`, `PASSWORD`, tokens)
   - Ausência de validação de entrada ou controle de acesso
   - Uso de `eval()`/`exec()`/`pickle.loads()` em dados não confiáveis
2. **Classificação:** para cada achado, informe:
   - **Vulnerabilidade** e categoria **OWASP Top 10**
   - **Severidade** (Crítica / Alta / Média / Baixa)
   - **Impacto na Tríade CIA** (Confidencialidade, Integridade, Disponibilidade)
3. **Correção Segura:** forneça o código refatorado aplicando:
   - Queries parametrizadas (`?` / `%s`)
   - Validação de entrada e menor privilégio
   - Separação de segredos em variáveis de ambiente
4. **Verificação:** apresente um teste simples demonstrando que a entrada maliciosa é neutralizada após a correção.
