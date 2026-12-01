"""Build the interactive broiler charts page with Plotly (Python).

Usage: python build_charts.py            -> charts/index.html loading plotly.js from cdn.plot.ly
       python build_charts.py --inline   -> same page with plotly.js embedded (works offline)

Sample data mirrors the web dashboard mockup. Reference weights come from
Fortaleza, Nicolas & Bradecina (2025), SAJAAS 5(1), Table 2 (Cobb broilers).
"""
import datetime as dt
import plotly.graph_objects as go
import plotly

GREEN, BLUE, AMBER, PURPLE, RED, TEAL = "#1F5F3A", "#3E6E9E", "#E0A030", "#8A4FA0", "#B3261E", "#2B8C8C"
INK, MUTED, GRID = "#1A2118", "#5A6656", "#E6ECE3"


def rgba(hex_color, a):
    h = hex_color.lstrip("#")
    r, g, b = int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)
    return f"rgba({r},{g},{b},{a})"


def fade(color):
    return dict(type="vertical", colorscale=[[0, rgba(color, 0)], [1, rgba(color, 0.32)]])


# ---------------- data (sample, same as the dashboard mockup) ----------------
REF = [(1, 0.055, 0.055), (7, 0.2605, 0.26817), (14, 0.60667, 0.65), (21, 0.84667, 0.975), (28, 1.24333, 1.45), (35, 1.72833, 1.94833)]
GOAL = 2.2
HOUSES = [
    ("House 1 · Batch 08", GREEN, [(1, 0.055), (5, 0.17), (9, 0.33)]),
    ("House 2 · Batch 07", BLUE, [(1, 0.055), (7, 0.25), (14, 0.59), (21, 0.86), (23, 1.02)]),
    ("House 3 · Batch 06", AMBER, [(1, 0.055), (7, 0.26), (14, 0.62), (21, 0.88), (28, 1.28), (35, 1.76), (40, 2.05)]),
]

TODAY = dt.date(2026, 11, 30)
dates = [TODAY - dt.timedelta(days=n) for n in range(6, -1, -1)]  # Nov 24 .. Nov 30
USAGE = {  # item -> (unit, colour, daily amounts Nov 24..30)
    "Finisher feed · House 2": ("sacks", GREEN, [6.5, 7, 7.5, 8, 8, 9, 9]),
    "Starter feed · House 1": ("sacks", BLUE, [2.5, 3, 3, 3.5, 4, 4, 4]),
    "Disinfectant · House 1/2": ("L", PURPLE, [0, 1, 0, 0, 1.5, 0, 0]),
    "Electrolytes + vitamins · House 2": ("kg", TEAL, [0, 0, 0.4, 0, 0.5, 0.5, 0]),
}


def ref_at(day, idx):
    if day < 1 or day > 35:
        return None
    for (d0, *v0), (d1, *v1) in zip(REF, REF[1:]):
        if day <= d1:
            return v0[idx] + (day - d0) / (d1 - d0) * (v1[idx] - v0[idx])
    return None


# ---------------- weight chart ----------------
w = go.Figure()
w.add_trace(go.Scatter(x=[r[0] for r in REF], y=[r[2] for r in REF], mode="lines", line=dict(width=0),
                       hoverinfo="skip", showlegend=False, name="best"))
w.add_trace(go.Scatter(x=[r[0] for r in REF], y=[r[1] for r in REF], mode="lines+markers", name="Reference (study control)",
                       line=dict(color=MUTED, width=2, dash="dot"), marker=dict(size=6, color=MUTED),
                       fill="tonexty", fillcolor="rgba(90,102,86,0.12)",
                       customdata=[r[2] for r in REF],
                       hovertemplate="Reference %{y:.2f} kg · best %{customdata:.2f} kg<extra></extra>"))
for name, color, pts in HOUSES:
    days = [p[0] for p in pts]
    kg = [p[1] for p in pts]
    pct = [f"{round(k / ref_at(d, 0) * 100)}% of reference" if ref_at(d, 0) else "past Day 35 (no reference)" for d, k in pts]
    w.add_trace(go.Scatter(x=days, y=kg, mode="lines+markers", name=name, line=dict(color=color, width=3, shape="spline"),
                           marker=dict(size=8, color="white", line=dict(color=color, width=2.5)),
                           fill="tozeroy", fillgradient=fade(color), customdata=pct,
                           hovertemplate="%{y:.2f} kg · %{customdata}<extra>" + name + "</extra>"))
w.add_hline(y=GOAL, line=dict(color="#9A5B00", width=1.5, dash="dash"),
            annotation_text=f"Goal {GOAL:.1f} kg", annotation_position="top left", annotation_font_color="#9A5B00")
w.update_layout(
    template="plotly_white", height=600, margin=dict(l=64, r=20, t=56, b=40),
    font=dict(family="Inter, system-ui, sans-serif", color=INK, size=13),
    hovermode="x unified", dragmode="pan",
    legend=dict(orientation="h", y=1.12, x=0, title_text="Click to show/hide: "),
    xaxis=dict(title="Day of age", range=[0, 46], dtick=7, gridcolor=GRID, zeroline=False,
               rangeslider=dict(visible=True, thickness=0.07), hoverformat="Day %{x}"),
    yaxis=dict(title="Average weight (kg per bird)", range=[0, 2.5], dtick=0.25, tickformat=".2f", ticksuffix=" kg", gridcolor=GRID, minor=dict(dtick=0.05, showgrid=True, gridcolor="#F4F6F2"), fixedrange=False),
    updatemenus=[
        dict(type="buttons", direction="right", x=0, y=-0.32, xanchor="left", showactive=True,
             bgcolor="#FFFFFF", bordercolor="#C9D3C5", font=dict(size=12),
             buttons=[
                 dict(label="All 45 days", method="relayout", args=[{"xaxis.range": [0, 46]}]),
                 dict(label="Week 1–2", method="relayout", args=[{"xaxis.range": [0, 15]}]),
                 dict(label="Week 3–4", method="relayout", args=[{"xaxis.range": [14, 29]}]),
                 dict(label="Week 5–6", method="relayout", args=[{"xaxis.range": [28, 46]}]),
             ]),
        dict(type="dropdown", x=1, y=1.2, xanchor="right", bgcolor="#FFFFFF", bordercolor="#C9D3C5",
             buttons=[dict(label="All houses", method="restyle", args=[{"visible": [True, True] + [True] * len(HOUSES)}])] +
                     [dict(label=n, method="restyle", args=[{"visible": [True, True] + [i == j for j in range(len(HOUSES))]}])
                      for i, (n, _, _) in enumerate(HOUSES)]),
    ],
)

# ---------------- consumption chart ----------------
c = go.Figure()
for item, (unit, color, vals) in USAGE.items():
    c.add_trace(go.Scatter(x=dates, y=vals, mode="lines+markers", name=f"{item} ({unit})",
                           line=dict(color=color, width=3, shape="spline"), marker=dict(size=7, color=color),
                           fill="tozeroy", fillgradient=fade(color),
                           hovertemplate="%{y} " + unit + "<extra>" + item + "</extra>"))
c.update_layout(
    template="plotly_white", height=420, margin=dict(l=56, r=20, t=56, b=40),
    font=dict(family="Inter, system-ui, sans-serif", color=INK, size=13),
    hovermode="x unified", dragmode="pan",
    legend=dict(orientation="h", y=1.14, x=0),
    xaxis=dict(title="Date", gridcolor=GRID, tickformat="%b %d", rangeslider=dict(visible=True, thickness=0.07),
               rangeselector=dict(buttons=[dict(count=3, label="3 days", step="day", stepmode="backward"),
                                           dict(count=7, label="7 days", step="day", stepmode="backward"),
                                           dict(step="all", label="All")], y=-0.42, x=0, bgcolor="#FFFFFF")),
    yaxis=dict(title="Used per day (sacks, kg or L)", rangemode="tozero", gridcolor=GRID),
    updatemenus=[dict(type="dropdown", x=1, y=1.24, xanchor="right", bgcolor="#FFFFFF", bordercolor="#C9D3C5",
                      buttons=[dict(label="All items", method="restyle", args=[{"visible": [True] * len(USAGE)}])] +
                              [dict(label=k, method="restyle", args=[{"visible": [i == j for j in range(len(USAGE))]}])
                               for i, k in enumerate(USAGE)])],
)

config = dict(responsive=True, displaylogo=False, scrollZoom=True,
              modeBarButtonsToRemove=["lasso2d", "select2d", "toImage"])
w_html = w.to_html(full_html=False, include_plotlyjs=False, config=config, div_id="weight")
c_html = c.to_html(full_html=False, include_plotlyjs=False, config=config, div_id="consumption")

rows = []
for name, color, pts in HOUSES:
    d, k = pts[-1]
    r = ref_at(d, 0)
    if r is None:
        r35 = REF[-1][1]
        rows.append((name, f"D{d}", f"{k:.2f} kg", f"D35: {r35:.2f} kg", "—",
                     "Above D35 reference" if k >= r35 else "Below D35 reference", "ok" if k >= r35 else "warn"))
    else:
        p = round(k / r * 100)
        best = ref_at(d, 1)
        st = ("Ahead of best result", "ahead") if k >= best else ("On track", "ok") if p >= 95 else ("Slightly behind", "warn") if p >= 85 else ("Behind", "bad")
        rows.append((name, f"D{d}", f"{k:.2f} kg", f"{r:.2f} kg (best {best:.2f})", f"{p}%", st[0], st[1]))
table_rows = "".join(f'<tr><td>{a}</td><td>{b}</td><td class="n">{c_}</td><td class="n">{d}</td><td class="n"><b>{e}</b></td><td><span class="pill {g}">{f}</span></td></tr>'
                     for a, b, c_, d, e, f, g in rows)

PLOTLY_JS = f"https://cdn.plot.ly/plotly-{plotly.offline.get_plotlyjs_version()}.min.js"

page = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Broiler growth charts</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap" rel="stylesheet">
<style>
/* VOICE: farm records desk, plain and exact
   IDEA: the grower's weigh book turned into charts you can zoom into
   PICTURE: two interactive Plotly charts (weight vs reference, daily consumption)
   COLOUR and TYPE: farm green #1F5F3A on white cards, Inter
   LAYOUT: finding first, chart, comparison table, then consumption */
:root{{color-scheme:light dark;--bg:light-dark(#F4F6F2,#121712);--ink:light-dark(#1A2118,#E8EDE6);--muted:light-dark(#5A6656,#A7B3A3);--card:#FFFFFF}}
:root[data-theme=light]{{color-scheme:light}}:root[data-theme=dark]{{color-scheme:dark}}
*{{box-sizing:border-box;min-width:0}}
body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 Inter,system-ui,sans-serif;overflow-x:clip}}
.band{{padding:clamp(20px,3vw,40px) max(4vw,16px);max-width:1240px;margin:auto}}
h1{{font-size:clamp(28px,4vw,40px);line-height:1.1;margin:0 0 6px;text-wrap:balance}}
h2{{font-size:20px;margin:0 0 4px}}
.lede{{color:var(--muted);margin:0 0 20px;max-width:70ch}}
.card{{background:var(--card);color:#1A2118;border-radius:16px;padding:18px;margin-bottom:20px;box-shadow:0 1px 2px rgba(0,0,0,.06)}}
.card p{{color:#5A6656;margin:0 0 8px;font-size:14px}}
.tips{{display:flex;flex-wrap:wrap;gap:8px;margin:6px 0 4px;font-size:13px;color:#5A6656}}
.tips span{{background:#EEF2EC;border-radius:999px;padding:4px 10px}}
.scroll{{overflow-x:auto}}
table{{width:100%;border-collapse:collapse;font-size:14px;margin-top:8px;min-width:620px}}
th{{text-align:left;color:#5A6656;font-weight:600;border-bottom:1px solid #E1E6DE;padding:8px 6px}}
td{{padding:9px 6px;border-bottom:1px solid #EEF2EC}}td.n{{white-space:nowrap}}
.pill{{font-size:12px;font-weight:600;padding:3px 9px;border-radius:999px;white-space:nowrap}}
.ok{{background:#E3F1E7;color:#1F5F3A}}.warn{{background:#FFF4E0;color:#6B3F00}}.bad{{background:#FDE2DF;color:#8A1F14}}.ahead{{background:#D9E2F2;color:#23395D}}
.src{{font-size:12px;color:#5A6656;line-height:1.5;margin-top:10px}}
.loading{{color:#5A6656;font-size:14px;padding:20px 0}}
</style></head><body>
<main class="band">
<h1>House 2 is on track; House 1 is slightly behind</h1>
<p class="lede">Average weight per bird against a Philippine Cobb broiler reference, and what each house used per day. Drag to pan, scroll or pinch to zoom, hover for exact values, double-click to reset.</p>

<section class="card" aria-labelledby="wt">
<h2 id="wt">Average weight vs. reference</h2>
<div class="tips"><span>Week buttons jump to a stage</span><span>Drag the strip below the chart to scroll days</span><span>Dropdown shows one house</span><span>Click a legend name to hide it</span></div>
<div id="wload" class="loading">Loading chart…</div>
{w_html}
<div class="scroll"><table><thead><tr><th>House · batch</th><th>Last weighed</th><th>Avg weight</th><th>Reference that day</th><th>% of reference</th><th>Status</th></tr></thead><tbody>{table_rows}</tbody></table></div>
<p class="src">Reference = Cobb broilers on plain drinking water; shaded range goes up to the best group in the same trial (Fortaleza, Nicolas &amp; Bradecina, 2025, Southeast Asian Journal of Agriculture and Allied Sciences 5(1), Table 2; 126 birds, Bulacan, Dec–Jan). Days between weigh days are interpolated; the study ends at Day 35. On track = 95%+ of reference · Slightly behind = 85–94% · Behind = under 85%. Flock weights are sample data.</p>
</section>

<section class="card" aria-labelledby="ct">
<h2 id="ct">Consumption per day</h2>
<div class="tips"><span>3 days / 7 days / All buttons below</span><span>Dropdown shows one item</span><span>Units differ by item</span></div>
<div id="cload" class="loading">Loading chart…</div>
{c_html}
<p class="src">Sample consumption from daily logs, Nov 24–30, 2026.</p>
</section>
</main>
<script src="{PLOTLY_JS}"></script>
<script>{{
  const done = () => {{ for (const id of ['wload','cload']) {{ const e = document.getElementById(id); if (e) e.remove(); }} }};
  if (window.Plotly) done(); else {{ for (const id of ['wload','cload']) {{ const e = document.getElementById(id); if (e) e.textContent = 'The chart library could not load. Check your connection and reload.'; }} }}
}}</script>
</body></html>"""

# Plotly's to_html emits scripts that call Plotly immediately; they must run after the library loads.
# Move the library tag ahead of the chart divs' inline scripts.
page = page.replace('<main class="band">', f'<script src="{PLOTLY_JS}"></script>\n<main class="band">', 1)
page = page.replace(f'</main>\n<script src="{PLOTLY_JS}"></script>', '</main>', 1)

import os, sys
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "index.html")
if "--inline" in sys.argv:  # embed plotly.js so the page works offline (about 4.8 MB)
    page = page.replace(f'<script src="{PLOTLY_JS}"></script>', "<script>" + plotly.offline.get_plotlyjs().replace("\ufffd", "\\ufffd") + "</script>", 1)
with open(out, "w", encoding="utf-8") as f:
    f.write(page)
print(PLOTLY_JS, len(page))
