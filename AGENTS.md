# provider-price

LLM provider price tracking repo. Two artifacts:

1. **Markdown price docs** (`price.md`, `compare.md`) — Vietnamese-language source of truth for subscription (sub) and pay-as-you-go (PAYG) pricing across LLM gateways, with per-provider verification dates and sources.
2. **Static web explorer** (`index.html` + `data.json`) — a zero-backend SPA that renders the parsed price data with client-side filters.

## Repo layout

| Path | Purpose |
|---|---|
| `price.md` | Raw price tables per provider (plans, model pricing, verification dates, sources list `[n]`) |
| `compare.md` | Ranking methodology + computed cheapest-by-sub/PAYG tables. Does not duplicate raw price tables |
| `web/build_data.py` | Parser: `price.md` → `data.json` (211 entries). Run after editing `price.md` |
| `index.html` | Single-file SPA: filters by sub/PAYG, model search, family (opus/astra/sol), provider, sort, cache-hit toggle |
| `data.json` | Generated dataset consumed by `index.html` — do not hand-edit |
| `Dockerfile`, `docker-compose.yml` | nginx:alpine image serving `index.html`, `data.json`, `.nojekyll`; port **8090** |

## Providers covered

Techopenclaw (credit, 100₫/cr PAYG), Claudible (credit, per-endpoint pricing), Experiential Labs (USD, $0.01/credit), Selora (USD, rolling 4h+weekly caps), InfinityRouter (USD PAYG + unpublished-quota subs), TrollLLM (USD PAYG with billing multipliers, 650₫/$1 assumed), OpenClaude (USD list price; quota unit unverified), MartLLM (USD PAYG marketplace, offers_now/paid_7d), OpenGateway (USD PAYG schedule price).

## Workflows

**Refresh prices:** follow the `llm-provider-price-refresh` skill — fetch each provider's JSON/HTML source, diff against old tables programmatically, splice new tables into `price.md`, recompute rankings in `compare.md`.

**Regenerate site data:**
```bash
python3 web/build_data.py   # writes data.json to repo root
docker compose up -d --build # rebuild local site at localhost:8090
```

**Deploy:** GitHub Pages serves the repo root on `main` — pushing `index.html`/`data.json` to `main` auto-deploys to https://knight1988.github.io/provider-price/. `.nojekyll` disables Jekyll processing.

## Conventions

- Content in `price.md`/`compare.md` is Vietnamese; keep model IDs, URLs, numbers exact.
- `compare.md` keeps formulas and rankings only; raw prices live in `price.md`.
- Ranking rules (in `compare.md` and the skill): workload = 80% input / 20% output over 1M tokens; FX reference 26,000₫/USD; family filters = `opus`/`astra`/`deepseek` substrings, `sol` as whole token; exclude `down`/`degraded` endpoints and unpublished-quota subs from rankings.
- Cost column in the site = `0.8*input + 0.2*output` per 1M tokens; "80% cache hit" variant uses provider cache-read price when available.
