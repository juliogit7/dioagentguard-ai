# DIO Agent — Especialização GuardiAI (AppSec e Segurança)

Neste projeto eu peguei o repositório base do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) e adaptei o agente usando apenas arquivos Markdown para ele funcionar como um mentor de segurança de aplicações (AppSec), sem treinar nenhum modelo — todo o comportamento vem das instruções, da persona e das skills.

## Por que escolhi essa especialização

Quando a gente pergunta algo de segurança para um chat comum, ele costuma jogar um monte de comandos ou respostas prontas sem saber como é o ambiente. A ideia aqui foi transformar o agente no **GuardiAI**: antes de sugerir qualquer ação, ele faz perguntas para entender o cenário (se é laboratório, qual stack roda, se está exposto na rede) e só depois orienta a correção de forma segura.

## O que eu criei e alterei

- `skills/vulnerability-analysis/SKILL.md`: roteiro que o agente segue quando alguém manda um código ou cenário de segurança para analisar.
- `skills/vulnerability-analysis/README.md`: resumo simples explicando para que serve a skill.
- `agent/knowledge/security-basics.md`: base com os conceitos de vulnerabilidade, ameaça, risco, tríade CID, matriz objetiva de severidade e boas práticas.
- `agent/persona.md`: adicionei o perfil **GuardiAI**, mantendo o jeito didático do DIO Agent, mas focado em investigação de contexto e postura defensiva.
- `AGENTS.md`: registrei `security-basics.md` na base de conhecimento e incluí a skill `vulnerability-analysis` na tabela de skills.
- `lab/app.py`: login simples em Python/SQLite intencionalmente vulnerável a SQL Injection para testes.
- `lab/app_corrigido.py`: versão corrigida com consulta parametrizada (`?`) e hash de senha com `PBKDF2-HMAC-SHA256` + *salt* aleatório.
- `lab/test_app.py`: testes automatizados com `unittest` comprovando o bypass no código vulnerável e o bloqueio na versão segura.
- `README.md`: este guia documentando o projeto, os testes e as evidências.

## Melhorias que adicionei ao projeto

1. **Relatório padronizado com critérios objetivos:** toda análise segue o mesmo modelo (**Ativo**, **Vulnerabilidade**, **Referência OWASP / MITRE ATT&CK**, **Tríade CID**, **Impacto**, **Probabilidade**, **Severidade** e **Mitigação**), seguindo a matriz `Impacto × Probabilidade` definida em `agent/knowledge/security-basics.md`.
2. **Alinhamento entre `AGENTS.md` e `SKILL.md`:** mantive a regra de fazer uma pergunta de contexto por vez para não sobrecarregar quem está usando o agente.
3. **Testes automatizados e proteção de senha em `app_corrigido.py`:** além de parametrizar o SQL, substituí o hash simples por `PBKDF2` com *salt* e criei testes em `lab/test_app.py`.

## Como rodar no harness e testar o laboratório

O importante é abrir o terminal **dentro da pasta raiz do projeto** (onde fica o `AGENTS.md`), senão o harness não encontra os arquivos da skill nem a persona:

```bash
cd dio-agent-guardiai
hermes
```

*(Também funciona em outros harnesses compatíveis com `AGENTS.md`, como Google Antigravity, Claude Code ou Codex.)*

Para rodar os testes automatizados do laboratório Python (sem dependências externas):

```bash
python -m unittest lab/test_app.py -v
```

## Diário do Projeto: Dificuldades e Aprendizados

- **Estrutura de pastas no upload:** na primeira publicação no GitHub, acabei subindo a pasta inteira dentro de outra subpasta, o que deixou o `README.md` raiz vazio. Ajustei para deixar `AGENTS.md`, `README.md`, `skills/`, `agent/`, `lab/` e `images/` direto na raiz do repositório.
- **Execução sem Python local:** como não podia instalar Python direto no meu VS Code local, usei o **Antigravity** para testar o agente com os arquivos de especialização e o **GitHub Codespaces** para validar scripts Python na nuvem.
- **Detalhes que fazem diferença em AppSec:** na revisão técnica, percebi que usar apenas SHA-256 puro para senhas em `app_corrigido.py` ainda seria fraco em produção, então atualizei para `PBKDF2` com *salt* aleatório e comparação em tempo constante.

## Evidências e Prints dos Testes

### 1. Análise do `lab/app.py` vulnerável e orientação de correção
![Análise do app.py vulnerável](images/01-analise-app-vulneravel.png)

### 2. Revalidação do `lab/app_corrigido.py` confirmando mitigação
![Revalidação do app_corrigido.py](images/02-revalidacao-corrigido.png)

### 3. Agente perguntando o contexto antes de sugerir comandos
![Perguntas de contexto antes de agir](images/03-perguntas-contexto.png)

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
