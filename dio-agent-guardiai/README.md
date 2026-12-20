# DIO Agent — Especialização GuardiAI (AppSec e Segurança)

Neste projeto eu peguei o repositório base do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) e adaptei o agente com novos arquivos Markdown para ele funcionar como um mentor de segurança de aplicações (AppSec), sem treinar nenhum modelo — tudo pelo que está escrito nas instruções, na persona e nas skills.

## Por que escolhi essa especialização

Quando a gente pergunta algo de segurança para um chat comum, ele costuma jogar um monte de comandos ou respostas prontas sem nem saber como é o ambiente. A ideia aqui foi transformar o agente no **GuardiAI**: antes de sair sugerindo solução, ele faz perguntas para entender o cenário (se é laboratório, qual banco usa, se está exposto na rede) e só depois orienta a correção de forma segura.

## O que eu criei e alterei

- `skills/vulnerability-analysis/SKILL.md`: o roteiro que o agente segue quando alguém manda um código ou cenário de segurança para analisar.
- `skills/vulnerability-analysis/README.md`: resumo simples explicando para que serve a skill.
- `agent/knowledge/security-basics.md`: base com os conceitos de vulnerabilidade, ameaça, risco, tríade CID e boas práticas.
- `agent/persona.md`: adicionei o perfil **GuardiAI**, mantendo o jeito didático do DIO Agent mas focado em segurança e análise de contexto.
- `AGENTS.md`: registrei o novo arquivo de conhecimento e incluí a skill `vulnerability-analysis` na tabela de skills.
- `lab/app.py` e `lab/app_corrigido.py`: códigos de login em Python/SQLite que criei para testar o agente primeiro com falha de SQL Injection e depois com a consulta parametrizada.
- `README.md`: este guia documentando o projeto.

## Melhoria que adicionei ao projeto

Além do fluxo das aulas, coloquei na skill um **modelo fixo de resposta** para toda análise de vulnerabilidade. Sempre que o agente encontra uma falha, ele preenche os mesmos campos (**Ativo**, **Vulnerabilidade**, **Referência OWASP / MITRE ATT&CK**, **Tríade CID**, **Impacto**, **Probabilidade**, **Severidade** e **Mitigação**). Assim fica bem mais fácil comparar problemas diferentes, como o `app.py` vulnerável e um servidor de laboratório exposto.

## Como rodar no harness

O importante é abrir o terminal **dentro da pasta raiz do projeto** (onde fica o `AGENTS.md`), senão o harness não encontra os arquivos da skill nem a persona.

```bash
cd dio-agent-guardiai
hermes
```

*(Também funciona em outros harnesses compatíveis com `AGENTS.md`, como o Google Antigravity, Claude Code ou Codex.)*

Para testar, pedi ao agente para:
1. Analisar o `lab/app.py` procurando falhas, explicar a exploração com o MITRE ATT&CK e mostrar como corrigir.
2. Conferir o `lab/app_corrigido.py` para validar que o SQL Injection foi resolvido.
3. Avaliar um cenário aberto (um servidor Ubuntu de laboratório exposto na internet) para confirmar que ele pergunta o contexto antes de sugerir qualquer comando.

## Skills disponíveis

| Skill | Quando o agente usa | Arquivo |
|-------|---------------------|---------|
| Plano de estudos | Organizar o que estudar e em quanto tempo | [`skills/study-plan/SKILL.md`](skills/study-plan/SKILL.md) |
| Destravar desafio | Ajudar em um desafio sem dar resposta pronta | [`skills/unblock-challenge/SKILL.md`](skills/unblock-challenge/SKILL.md) |
| Explicar conceito | Explicar termos técnicos de forma simples | [`skills/explain-concept/SKILL.md`](skills/explain-concept/SKILL.md) |
| Pesquisa na web | Buscar informações atualizadas na web | [`skills/web-search/SKILL.md`](skills/web-search/SKILL.md) |
| Revisão de portfólio | Dar feedback sobre projetos e GitHub | [`skills/portfolio-review/SKILL.md`](skills/portfolio-review/SKILL.md) |
| Caminho AI Builder | Escolher os próximos passos na trilha AI Builder | [`skills/ai-builder-path/SKILL.md`](skills/ai-builder-path/SKILL.md) |
| Análise de vulnerabilidades | Analisar falhas em código ou cenários de laboratório | [`skills/vulnerability-analysis/SKILL.md`](skills/vulnerability-analysis/SKILL.md) |

## Prints dos testes

Os prints das conversas e análises ficam salvos na pasta `images/`:

- `images/01-analise-app-vulneravel.png` — Análise do `lab/app.py` com SQL Injection e MITRE ATT&CK.
- `images/02-revalidacao-corrigido.png` — Nova verificação confirmando a correção em `lab/app_corrigido.py`.
- `images/03-perguntas-contexto.png` — Agente pedindo contexto antes de sugerir comandos em cenário de laboratório.
