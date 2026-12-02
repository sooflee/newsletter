# Data

This directory is the source of truth for the newsletter.

- `issues/NN.json` — one issue object per file. Edit one issue at a time.
- `regime_defs.json` — state spaces for the tracked regimes.
- `glossary.json` — shared hover-note definitions.
- `watchlist.json` — the forward watchlist.
- `daily_counts.json` — the daily classifier's records.
- `meta.json` — schema version and the note shown with the state.

`state.py` assembles these files into the single dict the renderers and validator
use. The old `regime_state.json` is a generated compatibility aggregate, not the
source of truth:

```sh
python3 -m current_regime.state merge
```
