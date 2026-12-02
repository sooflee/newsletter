# Architecture

The Current Regime is a weekly, data-driven newsletter. One issue is a JSON
object; the site, the email and the plain-text email all render from that same
object. The editorial rules and the step-by-step runbook live in
`.claude/skills/current-regime/`.

## Data flow

```text
sources.py ──► sources.txt / deepdive.txt ──► research dossiers
                                                   │
                                                   ▼
                                      data/issues/NN.json  (source of truth)
                                                   │
                              ┌────────────────────┼────────────────────┐
                              ▼                    ▼                    ▼
                       validate_issue.py     build_site.py     send_regime_email.py
                              │                    │                    │
                              ▼                    ▼                    ▼
                         house-rule lint       docs/issues/NN.html   email HTML + text
                                                   │
                                                   ▼
                                            docs/index.html
```

`layout.py` owns the section order. The site renderer and the email renderer both
walk the same block list, so the two outputs cannot drift apart. A
`layout: "two_section"` issue renders **The big regime changes** first and
**Smaller stories** second; an issue without the field keeps the legacy
three-act layout.

## Source of truth

- `data/issues/NN.json` — one issue object per file. Edit one issue at a time.
- `data/regime_defs.json` — the state spaces for the tracked regimes.
- `data/glossary.json` — shared hover-note definitions.
- `data/watchlist.json` — the forward watchlist.
- `data/daily_counts.json` — the daily classifier's idempotent records.
- `ledger/NN.md` — the human-readable ledger for issue NN; `ledger/index.md` is
  the table of contents.

`state.py` assembles those files into the single dict the renderers and validator
use. `python3 -m current_regime.state merge` writes a generated
`regime_state.json` compatibility aggregate; it is gitignored and not the source
of truth.

## Directory layout

```text
src/current_regime/     Python package
  sources.py            feed fetchers
  classify.py           story → regime classifier
  momentum.py           week-over-week HN attention
  coverage.py           coverage-debt ledger
  media.py              Wikimedia/NASA images and Yahoo/Polymarket series
  state.py              split-state loader/saver
  layout.py             shared section order
  regime_engine.py      diff, momentum and watchlist blocks
  validate_issue.py     editorial lint
  build_site.py         site renderer
  send_regime_email.py  email renderer and sender
  apply_fixes.py        exact-match audit fixes
  signups.py            IMAP sign-ups/unsubscribes
  sync_subscribers.py   Google Sheet → subscribers.txt
  add_subscriber.py     manual list edits
data/                   issue state (source of truth)
ledger/                 per-issue ledger
docs/                   generated site (GitHub Pages)
ops/                    launchd plist and weekly driver
integrations/           Google Apps Script endpoint
notes/                  next-issue seed notes
scripts/                small shell helpers
tests/                  unit and golden-render tests
```

## Commands

```sh
make fetch                 # pull all sources
make deepdive N=25         # pull the rotating deep-dive feeds
make momentum MON=2026-11-30 SUN=2026-12-06
make coverage              # coverage-debt ledger
make validate              # editorial lint
make build                 # render docs/
make check                 # validate + build
make test                  # unit tests
make preview               # email preview to the owner only
make send                  # send to subscribers (deliberate)
```

`PYTHONPATH=src` is exported by the Makefile. To run a module directly:

```sh
PYTHONPATH=src python3 -m current_regime.validate_issue
```

## Tests and CI

`tests/` covers the split-state loader, the validator, the two-section order and
the shared reader-text rules. `.github/workflows/check.yml` runs the validator,
the site build and the tests on every push and pull request.

## Secrets

`subscribers.txt` and `apps_script_key.txt` are local and gitignored. The Gmail
app password lives in the macOS Keychain (`the-current-regime` / `gmail`), never
in the repo. `integrations/google_sheets/apps_script_url.txt` is a public
deployment URL.
