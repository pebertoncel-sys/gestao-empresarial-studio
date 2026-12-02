# Gestão Empresarial Studio

Este projeto contém a skill open source `apoio-gestao`, para o Claude Code. Ajuda donos de pequenos negócios a entender problemas, comparar opções e planejar ações.

**Versão 0.1.0. Status: inicial.** Não passou por revisão de contador, advogado ou profissional de RH. Não tem vínculo com as instituições citadas e não garante resultado.

Os 12 casos de teste atenderam aos critérios na última execução de cada um. Ainda há defeitos conhecidos, como respostas um pouco longas. Veja os [resultados](tests/resultados.md).

## O que ela cobre

1. Contabilidade e gestão financeira
2. Marketing
3. Empreendedorismo e estratégia
4. Recursos Humanos

Ela usa quatro agentes especialistas e quatro de apoio: integração, fontes, didática e riscos. Só chama os que o caso pede.

O nome `apoio-gestao` foi escolhido porque diz o que a skill faz sem sugerir certificado. Outras opções foram `gestao-na-pratica` e `gestao-integrada`.

## Instalar

Você precisa do Claude Code. O formato foi conferido na versão 2.1.312.

### Testar sem instalar

Baixe o projeto e abra o plugin:

```powershell
git clone https://github.com/pebertoncel-sys/gestao-empresarial-studio.git
```

```powershell
claude --plugin-dir ./gestao-empresarial-studio
```

Depois digite:

```text
/apoio-gestao:apoio-gestao Meu caixa acaba antes do fim do mês. Como organizo?
```

### Instalar para todos os seus projetos

Abra o terminal dentro da pasta `gestao-empresarial-studio`. Confira antes se você já tem arquivos com esses nomes, pois a cópia pode substituí-los.

```powershell
New-Item -ItemType Directory -Force "$HOME/.claude/skills", "$HOME/.claude/agents"
```

```powershell
Copy-Item -Recurse ./skills/apoio-gestao "$HOME/.claude/skills/"
```

```powershell
Copy-Item ./agents/*.md "$HOME/.claude/agents/"
```

Abra uma nova sessão e use `/apoio-gestao`. Para um só projeto, copie para `.claude/skills/` e `.claude/agents/` dele.

Sem os agentes, a skill ainda funciona: ela faz os papéis um por vez e avisa que não houve revisão separada.

## Usar

Você pode digitar o comando ou descrever o problema. Informe só o necessário: local, setor, tamanho, fase e objetivo. Use totais ou números fictícios.

Para mudar a profundidade, peça "nível básico", "intermediário" ou "avançado". Para outro país, informe o local; a skill precisará pesquisar as regras de lá.

## Configurar

Nenhuma configuração é obrigatória. Os agentes usam leitura e busca, sem ferramentas para editar arquivos ou executar comandos. Busca e leitura da web dependem do que a sua sessão permite.

## Limites

- Não faz escrituração, guia, admissão ou parecer profissional.
- Não envia nem muda dados em sistemas externos sem autorização específica.
- Regras mudam. Abra a fonte e confirme com um profissional antes de decidir.
- Vídeos citados não foram assistidos e cursos não foram feitos pelo projeto.
- Pesquisa inicial no Brasil, em 2 de dezembro de 2026.

## Arquivos

| Caminho | Conteúdo |
|---|---|
| `skills/apoio-gestao/SKILL.md` | Instruções principais |
| `skills/apoio-gestao/references/` | Módulos, fontes, modelos, método e salvaguardas |
| `agents/` | Oito agentes |
| `tests/` | Casos e resultados |
| `.claude-plugin/plugin.json` | Dados do plugin |

Veja [como a pesquisa foi feita](skills/apoio-gestao/references/metodologia.md), a [bibliografia](skills/apoio-gestao/references/fontes.md), os [casos de teste](tests/casos-de-avaliacao.md) e os [resultados](tests/resultados.md).

## Licença

Este projeto é open source sob a [licença MIT](LICENSE). Ela cobre o conteúdo original deste repositório.

Links, vídeos, cursos, artigos, imagens, marcas e outros materiais de terceiros têm direitos próprios. Eles são apenas citados e não são licenciados pela MIT. O repositório não inclui cópias desses materiais nem código de terceiros. Veja [AVISOS.md](AVISOS.md).

Não houve auditoria jurídica deste projeto.
