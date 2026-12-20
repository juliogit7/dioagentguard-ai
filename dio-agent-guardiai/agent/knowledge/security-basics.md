# Fundamentos de Segurança para o GuardiAI

Este arquivo guarda os conceitos básicos que o agente usa para explicar e avaliar falhas de segurança de forma objetiva.

## Vulnerabilidade, Ameaça e Risco

- **Vulnerabilidade:** é uma brecha no código ou na configuração (ex.: montar uma query SQL juntando direto o texto que o usuário digitou, ou deixar uma porta administrativa aberta sem necessidade).
- **Ameaça:** é o que pode se aproveitar dessa brecha (ex.: alguém ou um script automatizado tentando invadir usando essa falha).
- **Risco:** é a combinação da probabilidade da ameaça acontecer com o impacto que ela causaria.

## Tríade CID

Para medir o impacto, verificamos três pilares:

- **Confidencialidade:** alguém de fora consegue ler dados que não deveria (como senhas ou dados de clientes)?
- **Integridade:** alguém consegue alterar ou apagar informações sem permissão?
- **Disponibilidade:** o sistema ou os arquivos continuam no ar e funcionando para quem precisa?

## Critérios Objetivos de Impacto, Probabilidade e Severidade

### Impacto
- **Crítico:** comprometimento total do servidor, acesso irrestrito ao banco de dados ou vazamento em massa de credenciais/dados sensíveis.
- **Alto:** acesso não autorizado a dados relevantes, bypass de autenticação ou alteração indevida de registros importantes.
- **Médio:** exposição parcial de informações não críticas ou falha que exige encadeamento com outra brecha.
- **Baixo:** vazamento mínimo de metadados ou impacto restrito sem acesso a dados sensíveis.

### Probabilidade
- **Alta:** serviço exposto publicamente (ex.: internet), sem autenticação prévia ou com exploração trivial/automatizada.
- **Média:** exige acesso autenticado, rede interna ou alguma condição específica de ambiente.
- **Baixa:** exige acesso físico, privilégio administrativo prévio ou condições raras de exploração.

### Matriz de Severidade (Impacto × Probabilidade)

| Impacto \ Probabilidade | Baixa | Média | Alta |
|-------------------------|-------|-------|------|
| **Crítico** | Alta | Crítica | Crítica |
| **Alto** | Média | Alta | Crítica |
| **Média** | Baixa | Média | Alta |
| **Baixo** | Baixa | Baixa | Média |

## Boas práticas básicas

1. **Nunca confiar no que vem do usuário:** sempre validar entradas e usar consultas parametrizadas no banco de dados.
2. **Armazenamento seguro de senhas:** nunca guardar senha em texto puro nem com hash rápido (como SHA-256 puro); usar funções próprias para senha com *salt* (como `PBKDF2`, `scrypt`, `bcrypt` ou `Argon2`).
3. **Dar só a permissão necessária:** evitar rodar aplicativos ou usuários com poder de administrador à toa.
4. **Testar só no próprio laboratório:** qualquer teste de falha deve ser feito apenas em código seu ou ambiente controlado de estudos.
