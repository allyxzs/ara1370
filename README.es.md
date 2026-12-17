# ARA 1370 — Curador de Lenguas Originarias

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![Demo](assets/demo.gif)

<img src="assets/logo.svg" width="120" alt="Logo ARA 1370">

**Una vitrina privada para metadatos de colecciones: el material restringido nunca es público.**

ARA 1370 selecciona y contextualiza registros de colecciones de lenguas originarias usando **solo metadatos** aportados por ti. Nunca inventa vocabulario, palabras, frases ni hechos sobre ninguna lengua o pueblo, ni usa nombres reales de lenguas/pueblos como ejemplo: `language_label` se muestra exactamente como lo proporcionó la comunidad.

## Qué hace

Cada elemento tiene `{id, title, language_label, authorization: documented|pending|unknown, provenance, access: public|restricted|community-only, format, metadata_fields_done, metadata_fields_total, community_review}` y cae en un estante:

- **Listo para vitrina pública** — solo si `authorization=documented` **y** `access=public` **y** `community_review=true` **y** completitud de metadatos ≥ 70%.
- **Restringido** — siempre que `access` no sea `public`. Nunca se muestra en una vitrina pública, sin excepción, por completo o documentado que esté.
- **En espera** — todo lo demás, con motivos explícitos (autorización no documentada, falta revisión comunitaria, metadatos por debajo del 70%).

También muestra conteos por estado y completitud media de metadatos. La demo es determinista, sin conexión y usa **colecciones explícitamente ficticias** (fecha fija 2026-12-17).

## Demo

```text
$ ./bin/ara1370 demo --lang es
ARA 1370 — Curador de Lenguas Originarias (demo ficticia, 2026-12-17)
- Fictional collection A       listo        metadata 90.0%
- Fictional collection B       listo        metadata 70.0%
- Fictional collection C       en espera    metadata 100.0% [authorization_not_documented]
- Fictional collection D       en espera    metadata 40.0% [community_review_missing, metadata_below_70]
- Fictional collection E       restringido  metadata 100.0% [access_not_public]
- Fictional collection F       restringido  metadata 50.0% [access_not_public]
6 items · ready 2 · on hold 2 · restricted 2 · avg completeness 75.0%
```

![Captura](assets/print.png)

![Gráfico](assets/grafico.svg)

## Cómo ejecutar

```bash
./bin/ara1370 demo                 # demo ficticia (--lang en|pt|es)
./bin/ara1370 curate exemplo/acervo.json
./bin/ara1370 grafico assets/grafico.svg
./bin/ara1370 serve                # http://127.0.0.1:13700
./bin/ara1370 --version
make test && make check
```

Solo biblioteca estándar de Python 3, cero dependencias. Interfaz completa en inglés (predeterminado), portugués y español, con selector visible y preferencia guardada.

## API (solo local, 127.0.0.1:13700)

- `GET /api/health` → `{"ok": true, "agente": "ara1370", "porta": 13700}`
- `GET /api/demo` → demo ficticia con curaduría
- `POST /api/curate` con `{"items": [...]}` → estantes, conteos, completitud media y vitrina pública (solo elementos listos)

## Privacidad

Local y privado: escucha solo en `127.0.0.1`, sin red externa, sin CDN, sin telemetría. Tus metadatos nunca salen de tu máquina.

## Límites honestos

Esta herramienta **no sustituye la gobernanza ni el consentimiento de las comunidades titulares**. La autorización y el acceso **los declaras tú y no se verifican** aquí. El material restringido o solo comunitario **nunca debe exponerse públicamente**. Ante la duda, no publiques: consulta a la comunidad. Un resultado «listo» es solo una revisión de metadados, nunca un permiso para publicar.

## Pruebas

`make test` ejecuta la suite unittest: regla de curaduría (restringido nunca listo; sin autorización documentada nunca listo; falta revisión comunitaria; umbral del 70%), demo ficticia, gráfico determinista y cobertura trilingüe (mismas claves i18n EN/PT/ES, selector, README enlazados).

## Licencia

MIT © 2026 allyxzs — ver [LICENSE](LICENSE).
