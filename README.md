# Broiler Farming Application

Design mockups and planning notes for a 45-day broiler grow-out management app for Philippine farms: houses and batches, daily logs, a 45-day vaccine and feed schedule, inventory and consumption, average weight against a reference, sales and buyers, workers, and costs.

This repository holds the **design stage**: no production code yet. The planned build is Svelte/SvelteKit (web, as a PWA) wrapped with Capacitor for iPhone and Android, on Azure. See [docs/project-brief.md](docs/project-brief.md).

## What's here

| Folder | Contents |
|---|---|
| `mockups/` | Source files of the design canvas: 9 phone screens (390 px wide; Home, Daily log, Inventory and Houses & batches are interactive) and the interactive desktop web app (`WebDashboard.dc.html`). `canvas.json` lays them out. |
| `charts/` | `build_charts.py` builds an interactive Plotly page (`index.html`): average weight vs. reference with zoom, pan, week buttons and a house dropdown, plus daily consumption with an item dropdown. |
| `docs/` | Project brief, inventory → daily log workflow, and the weight reference table with its source. |

### Viewing the mockups
The `.dc.html` files are templates for the Claude design canvas and need its runtime to render, so opening them directly in a browser shows the raw template. View them on the canvas instead:
- Mockups canvas: https://claude.ai/artifact/KKwFY6Zv8t6HpGNTeynugJ (private to the owner)
- Interactive charts: https://claude.ai/artifact/2os8r96LcxQ5VteCW9khPa (private to the owner)

### Building the charts page
```bash
cd charts
pip install -r requirements.txt
python build_charts.py            # index.html loads plotly.js from cdn.plot.ly
python build_charts.py --inline   # embeds plotly.js so the page works offline (~4.8 MB)
```
The committed `charts/index.html` is the `--inline` build, so it opens offline in any browser.

## Data note
All flock numbers, prices (₱) and names in the mockups are sample data. Weight reference values come from Fortaleza, Nicolas & Bradecina (2025), SAJAAS 5(1), Table 2. See [docs/weight-reference.md](docs/weight-reference.md).
