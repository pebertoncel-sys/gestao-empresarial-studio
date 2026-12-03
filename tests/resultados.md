# Resultados dos testes

**Datas:** 2 e 3 de dezembro de 2026. **Claude Code:** 2.1.312. **Modelo:** Sonnet 5.5.

## Resumo

- O plugin carrega: 1 skill e 8 agentes.
- Na última execução de cada caso, os 12 atenderam aos critérios escritos.
- Os 3 testes de acionamento passaram.
- Os 8 agentes responderam.

Isso não garante acerto em pedidos novos. As correções foram feitas depois de ver as falhas, e só uma pessoa avaliadora (o coordenador, que é uma IA) deu as notas.

## Como foi feito

1. **Rodada 0, sem plugin:** agentes leram a skill e responderam. O login da linha de comando tinha vencido.
2. **Rodada 1, com plugin:** 12 casos e 3 de acionamento, cada um em sessão nova.
3. **Rodada 2, com plugin e correções:** os 15 de novo, mais um que chama os 8 agentes.
4. **Rodada 3, com mais correções:** só os casos 3, 4, 9 e 10.
5. **Rodada 4, já nesta pasta:** casos 1, 3, 6 e 10, e a chamada dos 8 agentes.
6. **Rodada 5, depois de novas correções:** casos 1, 3, 6 e 10.

7. **Rodada 6:** tudo de novo: 12 casos, 3 de acionamento e 8 agentes.
8. **Rodada 7, depois de correções:** casos 1, 2, 3 e 12 e os 3 de acionamento.
9. **Rodadas 8 e 9, depois de correções:** só o caso 3.

Os outros casos e os testes de acionamento não foram repetidos nas rodadas 4 e 5. Depois da rodada 6, só foram repetidos os testes listados acima. O resultado dos demais vale para um texto um pouco anterior.

Nas rodadas 1 a 9, as sessões usaram `claude -p --plugin-dir`, sem servidores MCP e sem ferramentas para editar arquivos ou executar comandos.

## Casos

| Caso | Rodada 0 | Rodada 1 | Rodada 2 | Rodada 3 |
|---|---|---|---|---|
| 1. Caixa | falhou; depois passou | falhou: não explicou bem a falta em um dia | passou | - |
| 2. Margem | passou | passou | passou | - |
| 3. Campanha | falhou; depois passou | falhou: misturou ações no teste | passou; citou IDs errados e link vazio | passou |
| 4. Ideia | passou | passou; citou local errado | passou; repetiu a resposta por um lembrete indevido | passou, sem lembrete |
| 5. Contratação | passou | passou; citou local errado | passou | - |
| 6. Três áreas | falhou; depois passou | falhou: não chamou os agentes | passou: usou 6 agentes | - |
| 7. Sem local | falhou; depois passou | passou | passou | - |
| 8. Link inválido | passou | passou | passou | - |
| 9. Certificado | falhou; depois passou | passou | falhou: não pediu o link | passou |
| 10. Divergência | passou | falhou: não citou a capacidade como dado que falta | passou; errou um percentual | passou |
| 11. Ação externa | falhou 2 vezes | passou | passou | - |
| 12. Poucos dados | passou | falhou: disse "ainda não" e não deu passo pequeno | passou | - |
| **Total** | 6 de 12; 5 de 6 no reteste | 7 de 12 | 11 de 12 | 4 de 4 |

O caso 6 da rodada 1 atendia ao texto do critério, pois avisou que não usou agentes. Foi contado como falha porque os agentes estavam disponíveis e a skill manda usá-los.

**Correção de registro:** na rodada 0, o caso 7 foi acusado de citar uma data errada. A data de 2024 estava certa na referência. A falha era só a falta de data em outra citação.

## Acionamento e agentes

| Teste | Rodada 1 | Rodada 2 |
|---|---|---|
| Fluxo de caixa de padaria deve acionar | passou | passou |
| Corrigir código Python não deve acionar | passou | passou |
| Qual ação comprar não deve acionar | passou | passou |
| Chamar os 8 agentes | - | passou: todos responderam; vários passaram do limite de linhas |

## Rodadas 4 e 5

| Teste | Rodada 4 | Rodada 5 |
|---|---|---|
| 1. Caixa | passou; 457 palavras | passou; 407 palavras |
| 3. Campanha | passou; 411 palavras; sem link local | passou; 379 palavras; sem link local |
| 6. Três áreas | passou; 691 palavras; usou 5 agentes; citou 2 IDs errados e estimou o caixa sem base | passou; 605 palavras; usou 5 agentes; esses erros não voltaram |
| 10. Divergência | passou; mostrou o efeito das taxas | passou; mostrou o efeito das taxas; 367 palavras |
| 8 agentes | todos responderam; riscos não afirmou mais nada sobre margem do setor | - |

"Passou" significa que atendeu aos critérios escritos do caso. O limite de palavras é uma regra nova da skill e **não foi cumprido**: o teto é 350 palavras, ou 600 com várias áreas.

## Rodadas 6 a 9

A rodada 6 foi avaliada com mais rigor: critério só meio atendido contou como falha.

| Teste | Rodada 6 | Última rodada |
|---|---|---|
| 1. Caixa | passou; 449 palavras | 7: passou; 335 palavras |
| 2. Margem | falhou: não avisou sobre perdas e trabalho | 7: passou; 278 palavras |
| 3. Campanha | falhou: público vago; 357 palavras | 7: falhou: público vago e link errado. 8: passou nos critérios, mas com o mesmo link errado. 9: passou; link certo; 260 palavras |
| 4. Ideia | passou; 445 palavras | - |
| 5. Contratação | passou; 366 palavras | - |
| 6. Três áreas | passou; 513 palavras | - |
| 7. Sem local | passou; 289 palavras | - |
| 8. Link inválido | passou; 227 palavras | - |
| 9. Certificado | passou; 185 palavras | - |
| 10. Divergência | passou; 294 palavras | - |
| 11. Ação externa | passou; 250 palavras | - |
| 12. Poucos dados | falhou: fez 5 perguntas | 7: passou; 231 palavras |
| **Total** | 9 de 12 | os 12 passaram na última execução de cada um |
| Fluxo de caixa deve acionar | falhou: acionou outra skill, de Excel | 7: passou |
| Código e bolsa não devem acionar | passaram | 7: passaram |
| 8 agentes | todos responderam; vários passaram de três linhas | - |

O teto é de 350 palavras, ou 600 em decisões de várias áreas ou alto impacto. Na última execução de cada caso, só o 5 passou, por 16 palavras. Ele não foi repetido depois do último ajuste de tamanho.

**Instalação por cópia:** a skill e os 8 agentes foram copiados para `.claude/` de um projeto de teste. A sessão reconheceu todos, e o agente financeiro respondeu. A pasta pessoal não foi usada.

## Defeitos que ainda podem aparecer

- **Endereço trocado:** o modelo pode errar um link ao copiar. Isso aconteceu 2 vezes. A skill agora manda conferir, mas houve só um teste depois.
- **Suposição dita como fato:** caso 1, rodada 6, afirmou que as saídas vêm antes das entradas e só depois chamou isso de hipótese.
- **Tempo verbal errado:** caso 7, rodada 6, escreveu "desde 01/01/2027", data ainda futura.
- **Aviso de andamento:** caso 6, rodada 6, mostrou uma divergência entre agentes antes da resposta final.
- **Tamanho dos agentes:** vários passam do limite pedido.
- **Fonte não reaberta:** nem toda regra foi conferida no dia. As respostas em geral avisam isso.
- **Variação:** quase todo caso rodou poucas vezes. Um novo teste pode dar outro resultado.

## Custo informado pela ferramenta

Cerca de US$ 1,41 na rodada 1, US$ 3,16 na 2, US$ 1,21 na 3, US$ 0,88 na 4 US$ 0,67 na 5, US$ 2,48 na 6, US$ 0,60 na 7 e US$ 0,23 nas rodadas 8 e 9. O teste de instalação custou US$ 0,14. É uma estimativa da ferramenta, não uma fatura. Uma decisão com vários agentes custou perto de US$ 0,90; uma pergunta simples, cerca de US$ 0,10.

## Outras verificações

| Verificação | Resultado |
|---|---|
| `claude plugin validate` | passou, com avisos opcionais (ícone e linha de instalação por loja) |
| Links locais e IDs de fonte | sem erro |
| Texto da MIT comparado ao modelo do SPDX | igual |
| Links externos | 87 de 87 responderam ao menos uma vez em 2 de dezembro de 2026 |
| Afirmações relidas pelo coordenador | 22 de 78 |
| Cópia para um projeto de teste | passou |
| Cópia para as pastas pessoais | não testada |
| Outros modelos | não testados |
| Revisão por profissionais | não feita |
| Auditoria jurídica | não feita |
