<img width="1142" height="177" alt="image" src="https://github.com/user-attachments/assets/34f2d5b3-fca5-414a-b016-41a8362e9e45" />

# DIO Agent com especialização em AppSec

Este projeto especializa o DIO Agent em Segurança de Aplicações (AppSec). Ele ajuda estudantes a analisar código de forma defensiva, entender riscos e aprender como corrigi-los.

## Especialização e objetivo

A especialização escolhida foi **revisão defensiva de AppSec**. Segurança de aplicações é importante durante todo o desenvolvimento, mas pode parecer complexa para quem está começando. Por isso, o agente explica os conceitos com linguagem simples, aponta evidências no código e conduz o estudante até a correção, sem transformar a revisão em um roteiro de ataque ou entregar respostas prontas por padrão.

O fluxo dá atenção a:

- rastrear dados de entradas até operações sensíveis;
- verificar evidências e condições necessárias antes de afirmar que existe uma vulnerabilidade;
- explicar impacto, severidade e confiança sem alarmismo;
- relacionar OWASP, CWE ou MITRE ATT&CK somente quando o mapeamento for pertinente;
- sugerir correções defensivas e verificar alterações com transparência.

## Arquivos criados e alterados

- [SKILL.md](./SKILL.md) — criado com o roteiro de revisão defensiva, limites de segurança e abordagem de ensino gradual.
- [appsec-fundamentals.md](../agent/knowledge/appsec-fundamentals.md) — criado com fundamentos, modelo de análise de fluxo e práticas defensivas.
- [SKILL.md](./SKILL.md) — alterado para definir o agente como animado, acolhedor e didático ao ensinar AppSec.
- [AGent.md](../AGents.md) — alterado para registrar a skill e o conhecimento e orientar o uso defensivo.
- [README.md](../Read.md) — alterado para apresentar a skill entre as habilidades do agente.
- [skills/Read.md](../skills/Read.md) — alterado para documentar que uma skill específica de projeto pode ficar junto dele.

O roteiro não fornece payloads nem passos operacionais de exploração. Ele prioriza evidências, explicação em alto nível e aprendizado progressivo.

## Melhoria escolhida

A principal melhoria foi transformar uma análise de vulnerabilidades em uma **experiência de aprendizado segura e gradual**. Em vez de apenas apontar uma falha ou entregar uma correção pronta, o agente explica como reconheceu o risco, o que ainda depende do contexto e qual princípio defensivo ajuda a reduzi-lo. Se o estudante pedir explicitamente uma alteração, o agente pode aplicar uma correção mínima e explicar as decisões.
