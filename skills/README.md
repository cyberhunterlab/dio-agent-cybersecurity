🛡️ DIO Agent — Especialização em Cibersegurança

Este projeto é uma especialização do DIO Agent, transformando-o em um Mentor de Cibersegurança (AppSec & SecOps). Em vez de fornecer respostas ou comandos prontos de forma imediata, o agente atua de maneira consultiva: investiga o contexto do ambiente, avalia impacto, probabilidade e severidade com base na Tríade CID e orienta a remediação segura.

🎯 Por que esta especialização foi criada?

Em segurança da informação, aplicar correções ou comandos sem entender o ambiente pode causar indisponibilidade ou deixar vetores de ataque abertos. Esta evolução ensina o agente — por meio de arquivos estruturados em Markdown, sem retreinar modelos — a conduzir análises como um profissional de segurança faria: perguntando antes de agir e mantendo postura estritamente defensiva e ética.

📂 Arquivos Criados e Alterados

Abaixo estão todas as modificações realizadas sobre o repositório base:

Arquivo	Status	Descrição
skills/vulnerability-analysis/SKILL.md
	Criado	Roteiro operacional que obriga o agente a coletar contexto antes de propor comandos e define o template padrão de relatório de risco.
skills/vulnerability-analysis/README.md
	Criado	Documentação humana explicando o funcionamento, escopo e exemplos de uso da nova skill.
agent/knowledge/security-basics.md
	Criado	Base de conhecimento contendo conceitos de Vulnerabilidade, Ameaça, Risco, Tríade CID (Confidencialidade, Integridade e Disponibilidade) e boas práticas defensivas.
agent/persona.md
	Alterado	Adição de diretrizes de comportamento para atuação como Mentor de Cibersegurança Sênior (postura analítica, socrática e ética).
AGENTS.md
	Alterado	Registro da skill vulnerability-analysis na tabela principal de habilidades do agente.
agent/app.py
	Criado (Lab)	Código de laboratório utilizado nos testes de detecção e mitigação de SQL Injection.


✨ Melhoria Implementada

Como evolução adicional ao roteiro base, foi implementado um Formato Padronizado de Relatório de Risco diretamente na skill vulnerability-analysis. Sempre que o contexto é coletado, o agente estrutura o diagnóstico em quatro blocos obrigatórios:
1. Resumo do Cenário e Vetor de Ataque (com referência ao MITRE ATT&CK ou OWASP Top 10);
2. Matriz de Avaliação de Risco (classificando Impacto via Tríade CID, Probabilidade e Severidade Final);
3. Plano de Remediação e Hardening (passos seguros e priorizados);
4. Critérios de Validação (como testar e confirmar que a falha foi mitigada).

🚀 Como Rodar no Harness (Hermes)

1. Clone este repositório para a sua máquina local:bash
git clone https://github.com/cyberhunterlab/dio-agent-cybersecurity.git
cd dio-agent-cybersecurity
Use o código com cuidado.
2. Certifique-se de ter o Hermes instalado conforme a documentação oficial.
3. Abra o terminal exatamente na pasta raiz do projeto (onde está localizado o arquivo AGENTS.md) e execute:bash
hermes
Use o código com cuidado.
4. Inicie uma conversa descrevendo um código ou cenário de laboratório, por exemplo:"Tenho um servidor Ubuntu de laboratório exposto na internet e estou preocupado com a segurança dele. O que devo fazer?"

📸 Evidências de Testes e Validação

Nota Ética: Todos os testes foram conduzidos exclusivamente em código fictício (app.py) e cenários de laboratório isolados.

Etapa 1 — Análise de Vulnerabilidade (SQL Injection) e Correção em AppSec

1. Solicitação de análise inicial no código vulnerável (app.py)
