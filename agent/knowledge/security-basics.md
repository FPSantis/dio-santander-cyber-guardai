# Fundamentos de Segurança da Informação e AppSec (`security-basics`)

Base de conhecimento de cibersegurança utilizada pelo **GuardAI** para orientar análises de vulnerabilidades e recomendações defensivas.

## 1. Conceitos Fundamentais

- **Vulnerabilidade:** fraqueza em um sistema, código, configuração ou processo que pode ser explorada (ex.: concatenação direta de entrada do usuário em uma query SQL).
- **Ameaça:** qualquer agente, evento ou técnica com potencial de explorar uma vulnerabilidade e causar dano.
- **Risco:** probabilidade de uma ameaça explorar uma vulnerabilidade multiplicada pelo impacto no negócio.

## 2. Tríade CIA (Princípios da Segurança)

- **Confidencialidade:** garantir que informações sejam acessadas apenas por pessoas/sistemas autorizados (criptografia, controle de acesso, MFA).
- **Integridade:** assegurar que dados e códigos não sejam alterados de forma indevida (hashes, assinaturas digitais, validação de entrada, FIM).
- **Disponibilidade:** manter sistemas e dados acessíveis quando necessários (redundância, backups imutáveis 3-2-1, proteção contra DoS).

## 3. Principais Vulnerabilidades AppSec (OWASP Top 10)

1. **Injection (SQLi, Command Injection):** entrada não confiável interpretada como comando/consulta.
   - *Mitigação:* usar **queries parametrizadas (Prepared Statements)** ou ORMs seguros; nunca concatenar strings em SQL.
2. **Broken Access Control:** ausência de verificação de autorização no servidor.
   - *Mitigação:* validar permissões em toda rota/operação seguindo o princípio do menor privilégio.
3. **Cryptographic Failures & Hardcoded Secrets:** senhas em texto claro, chaves de API no código-fonte ou algoritmos obsoletos.
   - *Mitigação:* usar variáveis de ambiente/cofre de segredos, TLS moderno e hashing seguro (`argon2`/`bcrypt`) para senhas.
4. **Cross-Site Scripting (XSS):** renderização de entrada do usuário sem sanitização/escape no navegador.
   - *Mitigação:* escape contextual de saída e cabeçalhos `Content-Security-Policy (CSP)`.

## 4. Boas Práticas de Desenvolvimento Seguro

- **Validação de Entrada (Allowlist):** validar tipo, formato e tamanho de todo dado externo.
- **Defesa em Profundidade:** combinar múltiplas camadas (validação + queries parametrizadas + menor privilégio no banco + monitoramento).
- **Logs sem Dados Sensíveis:** registrar eventos de segurança sem expor senhas, tokens ou PII.
- **Dependências Atualizadas:** auditar bibliotecas regularmente contra CVEs conhecidas.
