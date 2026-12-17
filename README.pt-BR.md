# ARA 1370 — Curador de Línguas Originárias

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![Demo](assets/demo.gif)

<img src="assets/logo.svg" width="120" alt="Logo ARA 1370">

**Uma vitrine privada para metadados de acervo — material restrito nunca é público.**

O ARA 1370 seleciona e contextualiza registros de acervos de línguas originárias usando **só metadados**, fornecidos por você. Nunca inventa vocabulário, palavras, frases ou fatos sobre nenhuma língua ou povo, nem usa nomes reais de línguas/povos como exemplo: o `language_label` aparece exatamente como fornecido pela comunidade.

## O que faz

Cada item tem `{id, title, language_label, authorization: documented|pending|unknown, provenance, access: public|restricted|community-only, format, metadata_fields_done, metadata_fields_total, community_review}` e cai numa prateleira:

- **Pronto para vitrine pública** — só se `authorization=documented` **e** `access=public` **e** `community_review=true` **e** completude de metadados ≥ 70%.
- **Restrito** — sempre que `access` não é `public`. Nunca exibido em vitrine pública, sem exceção, por mais completo ou documentado que esteja.
- **Em espera** — todo o resto, com motivos explícitos (autorização não documentada, revisão comunitária ausente, metadados abaixo de 70%).

Também mostra contagens por estado e completude média de metadados. A demo é determinística, offline e usa **coleções explicitamente fictícias** (data fixa 2026-12-17).

## Demo

```text
$ ./bin/ara1370 demo --lang pt
ARA 1370 — Curador de Línguas Originárias (demo fictícia, 2026-12-17)
- Fictional collection A       pronto       metadata 90.0%
- Fictional collection B       pronto       metadata 70.0%
- Fictional collection C       em espera    metadata 100.0% [authorization_not_documented]
- Fictional collection D       em espera    metadata 40.0% [community_review_missing, metadata_below_70]
- Fictional collection E       restrito     metadata 100.0% [access_not_public]
- Fictional collection F       restrito     metadata 50.0% [access_not_public]
6 items · ready 2 · on hold 2 · restricted 2 · avg completeness 75.0%
```

![Print](assets/print.png)

![Gráfico](assets/grafico.svg)

## Como rodar

```bash
./bin/ara1370 demo                 # demo fictícia (--lang en|pt|es)
./bin/ara1370 curate exemplo/acervo.json
./bin/ara1370 grafico assets/grafico.svg
./bin/ara1370 serve                # http://127.0.0.1:13700
./bin/ara1370 --version
make test && make check
```

Só biblioteca padrão do Python 3, zero dependências. Interface completa em inglês (padrão), português e espanhol, com seletor visível e preferência salva.

## API (só local, 127.0.0.1:13700)

- `GET /api/health` → `{"ok": true, "agente": "ara1370", "porta": 13700}`
- `GET /api/demo` → demo fictícia com curadoria
- `POST /api/curate` com `{"items": [...]}` → prateleiras, contagens, completude média e vitrine pública (só itens prontos)

## Privacidade

Local e privado: escuta só em `127.0.0.1`, sem rede externa, sem CDN, sem telemetria. Seus metadados nunca saem da sua máquina.

## Limites honestos

Esta ferramenta **não substitui a governança nem o consentimento das comunidades detentoras**. Autorização e acesso são **declarados por você e não são verificados** pela ferramenta. Material restrito ou só da comunidade **nunca deve ser exposto publicamente**. Em dúvida, não publique — consulte a comunidade. Um resultado "pronto" é só uma checagem de metadados, nunca permissão para publicar.

## Testes

`make test` roda a suíte unittest: regra de curadoria (restrito nunca pronto; sem autorização documentada nunca pronto; revisão comunitária ausente; limiar de 70%), demo fictícia, gráfico determinístico e cobertura trilíngue (mesmas chaves i18n EN/PT/ES, seletor, READMEs linkados).

## Licença

MIT © 2026 allyxzs — veja [LICENSE](LICENSE).
