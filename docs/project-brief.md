# 45-Day Broiler App: project brief (saved Nov 30, 2026)

A broiler grow-out management app for Philippine farms, covering one 45-day batch at a time across multiple houses. It starts with Mark's own farm and could later be sold as a subscription to smaller farms.

## Links
- Screen mockups canvas (phone screens + interactive desktop web app): https://claude.ai/artifact/KKwFY6Zv8t6HpGNTeynugJ
- Interactive Plotly charts page (weight vs reference, consumption): https://claude.ai/artifact/2os8r96LcxQ5VteCW9khPa
- Related notes: [inventory-workflow.md](inventory-workflow.md), [weight-reference.md](weight-reference.md)

## Screens so far
Phone mockups (390×844): Dashboard (with an all-batches strip), Daily log (with a "Logged by" picker), 45-day schedule, Harvest & costs, Workers & staff, Sales & buyers, Houses & batches, Start a batch.

Desktop web app (interactive mockup), with a side menu:
- **Overview** dashboard: house filter (all houses or one) · birds alive, avg weight vs goal, total expenses, cost per bird / per kg · batch timeline (Day 1–45, phases, vaccine/task dots, today marker, harvest date) · average weight over time with study reference line/range, 0.25 kg gridlines, on-track table · expenses by category · inventory & consumption (days-of-stock-left bars, consumption line chart with fading fill and an item dropdown) · performance by house (editable goal weight) · low-stock alert.
- **Houses & batches**: add house, start batch (chicks placed, auto batch number), end/remove batch, remove empty house (confirm step).
- **Daily logs**: house, logged by, water, deaths, max °C, average weight (shows the reference for that day), consumption lines picked from inventory.
- **Schedule** (tick tasks), **Inventory** (brand name, category, qty, unit, assigned house/shared storage, warn-below, expiry; receive stock; stock movements history), **Sales & buyers** (mark paid), **Workers** (add; "name only" workers without a login).

## Key decisions
- Every batch belongs to a house, and every house to a farm. Each house keeps its own logs, schedule, sales and costs.
- Inventory first: items must be in inventory before they can be used, and use is recorded only through the daily log (see inventory-workflow.md). Tools are not consumed.
- Weight benchmark: Fortaleza, Nicolas & Bradecina (2025), SAJAAS 5(1), Table 2, Cobb broilers, control group as the reference (see weight-reference.md). Only measured to Day 35. Replace with official Cobb or buyer targets later.
- Charts: Plotly (plotly.js in the real Svelte app, or Python/Plotly in Azure Functions). They're on a separate page only because the design canvas can't load chart libraries.
- End batch should archive (keep history) in the real app, not delete.

## Tech plan
- Front end: Svelte/SvelteKit, built as a PWA (Progressive Web App) for web; Capacitor wraps it for iPhone (App Store) and Android (Google Play). The same code also works on tablets.
- Azure: Static Web Apps, Azure SQL (free offer, then serverless), Microsoft Entra External ID (free to 50,000 MAU), Blob Storage (photos), Notification Hubs (reminders), Communication Services (email), Azure Functions.
- Multi-farm: a `FarmId` on every table, a `FarmMembers (UserId, FarmId, Role)` table, and Azure SQL row-level security. Roles: Owner, Manager, Caretaker, Viewer.
- Offline-first daily logs with sync, since farm signal is weak.

## Business model notes
- Price per farm, not per user, with caretakers included. Explored ₱400–₱500/month. Break-even at ₱400 is about 11 farms for running costs, about 50 with a support helper, about 180 to also pay the owner ~₱50k/month. Azure stays cheap at 300 farms (~$20–60/month).
- Smaller farms: free tier + ₱49–₱99 per batch prepaid passes; GCash/Maya through PayMongo, Xendit or HitPay; RevenueCat for in-app subscriptions.
- Philippine VAT on digital services (RA 12023): 12%, with BIR registration required above ₱3M annual sales to Philippine customers. Get cross-border tax/legal advice before charging.
- App stores: Apple $99/year; Google $25 once, with a 12-tester, 14-day closed test for new personal accounts.

## Open next steps
- Connect the timeline dots to Schedule tasks; add an "Add task" form and an editable schedule template.
- Expenses page (the add-expense form was removed from Overview).
- Stock adjustment with a reason (owner-approved); cost per unit on stock-in, so consumption feeds batch expenses.
- Optionally rebuild the web mockup as a standalone prototype page with Plotly embedded.
