# ARA 1370 — Curator of Indigenous Languages

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![Demo](assets/demo.gif)

<img src="assets/logo.svg" width="120" alt="ARA 1370 logo">

**A private showcase shelf for collection metadata — restricted material is never public.**

ARA 1370 selects and contextualizes Indigenous-language collection records using **metadata only**, supplied by you. It never invents vocabulary, words, phrases or facts about any language or people, and it never supplies real language or people names as examples: `language_label` is shown exactly as provided by the community.

## What it does

Each item carries `{id, title, language_label, authorization: documented|pending|unknown, provenance, access: public|restricted|community-only, format, metadata_fields_done, metadata_fields_total, community_review}` and lands on one shelf:

- **Ready for public showcase** — only if `authorization=documented` **and** `access=public` **and** `community_review=true` **and** metadata completeness ≥ 70%.
- **Restricted** — whenever `access` is not `public`. Never shown in a public showcase, with no exception, however complete or documented it is.
- **On hold** — everything else, with explicit reasons (authorization not documented, community review missing, metadata below 70%).

It also reports counts per state and average metadata completeness. The demo is deterministic, offline and uses **explicitly fictional collections** (fixed date 2026-12-17).

## Demo

```text
$ ./bin/ara1370 demo
ARA 1370 — Curator of Indigenous Languages (fictional demo, 2026-12-17)
- Fictional collection A       ready        metadata 90.0%
- Fictional collection B       ready        metadata 70.0%
- Fictional collection C       on hold      metadata 100.0% [authorization_not_documented]
- Fictional collection D       on hold      metadata 40.0% [community_review_missing, metadata_below_70]
- Fictional collection E       restricted   metadata 100.0% [access_not_public]
- Fictional collection F       restricted   metadata 50.0% [access_not_public]
6 items · ready 2 · on hold 2 · restricted 2 · avg completeness 75.0%
```

![Screenshot](assets/print.png)

![Chart](assets/grafico.svg)

## Run

```bash
./bin/ara1370 demo                 # fictional demo (--lang en|pt|es)
./bin/ara1370 curate exemplo/acervo.json
./bin/ara1370 grafico assets/grafico.svg
./bin/ara1370 serve                # http://127.0.0.1:13700
./bin/ara1370 --version
make test && make check
```

Python 3 standard library only, zero dependencies. The web interface is complete in English (default), Portuguese and Spanish, with a visible selector and saved preference.

## API (local only, 127.0.0.1:13700)

- `GET /api/health` → `{"ok": true, "agente": "ara1370", "porta": 13700}`
- `GET /api/demo` → curated fictional demo
- `POST /api/curate` with `{"items": [...]}` → shelves, counts, average completeness and the public showcase (ready items only)

## Privacy

Local and private: binds only to `127.0.0.1`, no external network, no CDN, no telemetry. Your metadata never leaves your machine.

## Honest limits

This tool **does not replace the governance or consent of the holder communities**. Authorization and access are **declared by you and are not verified** by the tool. Restricted or community-only material must **never be exposed publicly**. When in doubt, do not publish — ask the community. A "ready" result is only a metadata checklist, never permission to publish.

## Tests

`make test` runs the unittest suite: the curation rule (restricted never ready; undocumented authorization never ready; missing community review; the 70% threshold), the fictional demo, deterministic chart, and trilingual coverage (same i18n keys in EN/PT/ES, selector, linked READMEs).

## License

MIT © 2026 allyxzs — see [LICENSE](LICENSE).
