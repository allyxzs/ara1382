# ARA 1382 — Archivo de Genealogía Cultural

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

![logo](assets/logo.svg)

> Cada certificado en su cajón, cada nombre preservado.

**Preserva registros y metadatos de genealogía cultural.** (Python, verde archivo / fichero de certificados.)

![print](assets/print.png)

## Qué hace

Local/private agent: analyzes the JSON you provide, scores each entry, ranks the
results and surfaces explicit warnings (missing consent/provenance/sources/metadata,
depending on the domain). Trilingual interface EN (default) / PT / ES with a visible
selector and saved preference.

## Resultado real de la demo

Fixed offline demo (`./bin/ara1382 demo`, reference date 2026-12-17) — average score **79**:

| Elemento | Puntuación |
|---|---|
| R001 Maria Rossi | 100 |
| R002 João Almeida | 88 |
| R003 Maria Rossi | 50 |

![chart](assets/grafico.svg)

## Cómo ejecutar

```sh
./bin/ara1382 demo
./bin/ara1382 archive exemplo/registros.json
./bin/ara1382 grafico assets/grafico.svg
./bin/ara1382 serve   # http://127.0.0.1:13820
make check
```

## API

- `GET /api/health` → `{"ok":true,"agente":"ara1382","porta":13820}`
- `GET /api/demo`
- `POST /api/archive` with the JSON shown in `exemplo/registros.json`

## Pruebas

`make check` runs the test suite (including trilingual EN/PT/ES coverage: same i18n
keys, selector, saved preference, three linked READMEs), regenerates the chart and
diffs it byte-for-byte, and runs the demo and the main command on the example.

## Privacidad

Runs only on `127.0.0.1:13820`. No external network, no CDN, no telemetry,
standard library only, zero dependencies. Your data never leaves your machine.

## Límites honestos

Scores are transparent heuristics over the fields you provide — they do not verify
facts, authenticity, consent or rights in the real world, and do not replace
community consultation, professional archivists/curators, or official records.
Fictional demo data only.

## Licencia

MIT © 2026 allyxzs — see [LICENSE](LICENSE).
