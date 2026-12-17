# Fundamentos de Segurança da Informação

Este documento serve como base conceitual para orientar análises de segurança, avaliação de riscos e boas práticas defensivas.

## 1. Conceitos Essenciais
- **Vulnerabilidade:** Fraqueza, falha de configuração ou bug em um sistema, código ou processo que pode ser explorado por uma ameaça (ex: consulta SQL sem parametrização).
- **Ameaça (Threat):** Qualquer agente, circunstância ou evento com potencial de explorar uma vulnerabilidade e causar dano (ex: atacante externo, malware, erro humano).
- **Risco (Risk):** A probabilidade de uma ameaça explorar uma vulnerabilidade multiplicada pelo impacto que isso causaria ao negócio ou sistema.

## 2. Tríade CID (CIA Triad)
Toda análise de impacto deve avaliar o comprometimento destes três pilares:
- **Confidencialidade:** Garantia de que a informação seja acessada apenas por pessoas ou sistemas autorizados.
- **Integridade:** Garantia de que os dados e sistemas não sejam alterados ou destruídos de forma não autorizada.
- **Disponibilidade:** Garantia de que sistemas e dados estejam acessíveis e operacionais quando necessários.

## 3. Boas Práticas Defensivas
- **Princípio do Menor Privilégio (Least Privilege):** Usuários e serviços devem ter apenas as permissões estritamente necessárias para suas funções.
- **Defesa em Profundidade (Defense in Depth):** Aplicação de múltiplas camadas de controle (rede, aplicação, autenticação, monitoramento).
- **Validação e Sanitização de Entradas:** Nunca confiar em dados fornecidos pelo usuário; utilizar consultas parametrizadas (*Prepared Statements*) e validação rigorosa.
- **Segurança por Padrão (Secure by Default):** Manter portas desnecessárias fechadas, serviços atualizados e configurações restritivas desde a implantação.
