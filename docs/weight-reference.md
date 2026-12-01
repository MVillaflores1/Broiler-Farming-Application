# Weight reference used in the app

Source: Fortaleza, R., Nicolas, H. J., & Bradecina, J. M. S. (2025). Growth and Carcass Traits of Chicken Supplemented with Preparations of Butterfly Pea (Clitoria ternatea) at Varying Inclusion Frequencies. Southeast Asian Journal of Agriculture and Allied Sciences (SAJAAS), 5(1), pp. 71–80. Table 2. https://doi.org/10.63943/sajaas.vol5iss1art86pp68-77 (published under CC BY-NC-SA 4.0; the paper itself is not included in this repository).

Study conditions: Cobb broilers, 126 birds (6 groups × 3 replicates × 7 birds), Bulacan, Philippines, December–January, deep litter, ad libitum commercial booster then starter feed. Day-old chicks weighed 50–60 g.

| Day | Reference: control group A1 (plain water), g | Best group A2 (butterfly pea fermented juice, 10%), g |
|---|---|---|
| 1 | ~55 (placement, 50–60 g) | ~55 |
| 7 | 260.50 | 268.17 |
| 14 | 606.67 | 650.00 |
| 21 | 846.67 | 975.00 |
| 28 | 1,243.33 | 1,450.00 |
| 35 | 1,728.33 | 1,948.33 |

Other study figures: FCR control 1.87, best 1.62 (Table 3). Mortality 0.50–1.17% (Table 4).

How the app uses it (web mockup, Overview → Average weight over time):
- Dotted reference line = control group, shaded band = control to best group.
- Each house's latest weigh-in is compared with the reference for that day, interpolated linearly between weigh days.
- Status: On track ≥ 95% of reference · Slightly behind 85–94% · Behind < 85% · Ahead of best result if at or above the best group.
- After Day 35 there is no reference (the study stopped). The app compares against Day 35 and says so.
- The daily log weight field shows the reference for the house's current day.

Caveat: this is one small trial, not an official Cobb breed-standard table. Swap in Cobb 500 performance objectives or the integrator's targets later if available.
