# Fundamentos de Segurança para o GuardiAI

Este arquivo guarda os conceitos básicos que o agente usa para explicar e avaliar falhas de segurança sem complicar demais.

## Vulnerabilidade, Ameaça e Risco

- **Vulnerabilidade:** é uma brecha no código ou na configuração (ex.: montar uma query SQL juntando direto o texto que o usuário digitou, ou deixar uma porta aberta sem necessidade).
- **Ameaça:** é o que pode se aproveitar dessa brecha (ex.: alguém ou um robô tentando invadir usando essa falha).
- **Risco:** é a chance da ameaça acontecer multiplicada pelo estrago que ela faria se desse certo.

## Tríade CID

Para saber o tamanho do estrago, a gente olha três coisas:

- **Confidencialidade:** alguém de fora consegue ler dados que não deveria (como senhas ou dados de clientes)?
- **Integridade:** alguém consegue alterar ou apagar informações sem permissão?
- **Disponibilidade:** o sistema ou os arquivos continuam no ar e funcionando para quem precisa?

## Critérios de Impacto, Probabilidade e Severidade

- **Impacto (Baixo, Médio, Alto ou Crítico):** o tamanho do prejuízo se a falha for explorada.
- **Probabilidade (Baixa, Média ou Alta):** quão fácil é explorar essa falha hoje (por exemplo, se está aberto na internet sem senha, a chance é alta).
- **Severidade (Baixa, Média, Alta ou Crítica):** a prioridade final para corrigir o problema.

## Boas práticas básicas

1. **Nunca confiar no que vem do usuário:** sempre validar entradas e usar consultas parametrizadas no banco de dados.
2. **Dar só a permissão necessária:** evitar rodar aplicativos ou usuários com poder de administrador à toa.
3. **Não depender de uma defesa só:** juntar código bem feito, firewall, senhas fortes e logs ajuda a segurar falhas.
4. **Testar só no próprio laboratório:** qualquer teste de falha deve ser feito apenas em código seu ou ambiente controlado de estudos.
