# Prediction Markets Quant

Public log of a 6-month career transition from product management into risk and quant work at prediction markets.

## What lives here

- `src/` — Python implementations of prediction market mechanisms
  - `lmsr/` — Logarithmic Market Scoring Rule (Hanson 2003) and variants
  - `data/` — Data pullers for Polymarket, Kalshi, Manifold, and other public APIs
  - `analysis/` — Bayesian models, calibration analysis, risk analytics
- `notebooks/` — Jupyter notebooks for exploration, experiments, and visualisation
- `notes/` — Reading notes on papers and protocol documentation
  - `papers/` — Per-paper structured summaries
  - `reading_log/` — Weekly reading log
- `blog_drafts/` — Drafts of blog posts before publishing
- `trading_log/` — Personal trading journal (Polymarket / Kalshi / Manifold P&L, calibration stats)
- `data/` — Cached data pulls (gitignored)

## Setup

Requires Python 3.10 or newer.

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Roadmap

Following a structured 6-month plan covering probability theory, market scoring rule mechanics, Bayesian inference, and applied prediction market analysis. See `roadmap.md`.

## Current progress

_Started: [date]_

- [ ] Month 1 — Probability foundation + LMSR mastery
- [ ] Month 2 — Bayesian + FPMM + Domain deep-dive
- [ ] Month 3 — Advanced mechanisms + First analytical memo
- [ ] Month 4 — Domain expertise + Networking + XO Market leverage
- [ ] Month 5 — Original research + Trading edge + Resume prep
- [ ] Month 6 — Applications + Continued publishing + Interviews

## License

MIT
