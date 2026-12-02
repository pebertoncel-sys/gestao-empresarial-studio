# Resultados dos testes

**Data:** 2 de dezembro de 2026. **Claude Code:** 2.1.312. **Modelo:** Sonnet 5.5.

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

Os outros casos e os testes de acionamento não foram repetidos nas rodadas 4 e 5. Os resultados deles valem para uma versão um pouco anterior do texto.

Nas rodadas 1 a 5, as sessões usaram `claude -p --plugin-dir`, sem servidores MCP e sem ferramentas para editar arquivos ou executar comandos.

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

## Defeitos que ainda podem aparecer

- **Tamanho:** na rodada 5, as quatro respostas passaram do teto, entre 5 e 57 palavras. Na chamada dos 8 agentes, alguns passaram de três linhas.
- **Frases sem fonte:** caso 6, rodada 5, escreveu "marmita vive de recompra". Caso 3 escreveu "costuma", mas marcou como hipótese.
- **Prazo que não combina:** caso 6, rodada 5, usou recompra em 30 dias para parar um teste de 14 dias.
- **Número pouco claro:** caso 10, rodada 5, falou em margem de R$ 20 para R$ 2 sem repetir os preços. É 100 × 90% − 70 = 20 e 80 × 90% − 70 = 2.
- **Fonte não reaberta:** nem toda regra foi conferida no dia. As respostas em geral avisam isso.

## Custo informado pela ferramenta

Cerca de US$ 1,41 na rodada 1, US$ 3,16 na 2, US$ 1,21 na 3, US$ 0,88 na 4 e US$ 0,67 na 5. É uma estimativa da ferramenta, não uma fatura. Uma decisão com vários agentes custou perto de US$ 0,90; uma pergunta simples, cerca de US$ 0,10.

## Outras verificações

| Verificação | Resultado |
|---|---|
| `claude plugin validate` | passou, com avisos opcionais (ícone e linha de instalação por loja) |
| Links locais e IDs de fonte | sem erro |
| Texto da MIT comparado ao modelo do SPDX | igual |
| Links externos | 87 de 87 responderam ao menos uma vez em 2 de dezembro de 2026 |
| Afirmações relidas pelo coordenador | 22 de 78 |
| Cópia para as pastas pessoais | não testada |
| Outros modelos | não testados |
| Revisão por profissionais | não feita |
| Auditoria jurídica | não feita |
