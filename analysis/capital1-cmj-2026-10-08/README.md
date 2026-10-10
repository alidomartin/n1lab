# Capital 1 — CMJ profile, 8 Oct 2026

ForceDecks countermovement jump, body mass only, 20 athletes tested 7:25–8:20 AM PHT.

## Run

```
python3 analysis/capital1-cmj-2026-10-08/01_profile.py   # descriptives, z-scores, bands, archetypes
python3 analysis/capital1-cmj-2026-10-08/02_groups.py    # mass groups, power→height regression, residuals
python3 analysis/capital1-cmj-2026-10-08/03_protocol.py  # test-order drift check, rep-count audit
python3 analysis/capital1-cmj-2026-10-08/04_charts.py    # SVG charts, cards, table → parts.json
python3 analysis/capital1-cmj-2026-10-08/05_page.py      # → reports/capital1-cmj-2026-10-08.html
```

Scripts are ordered and stateful: 01 writes `athletes.json` and `squad.json`, 02 adds the
residual field, 04 reads both. Run them in sequence.

## Profile metrics

Jump height (impulse–momentum), peak power, peak power per body mass, concentric impulse
at 100 ms. Derived: impulse per kg, first-100 ms share of takeoff impulse, takeoff
velocity, takeoff momentum, residual against the power→height model.

## Data decisions

- Rachel Jorvina tested twice. The 8:08 AM record (2 reps, concentric impulse at 100 ms of
  26.5 N·s, >3 SD below squad mean, with no matching drop in peak power) is excluded as a
  technique fault. The 8:05 AM record is used. n = 20.
- Rep counts were not uniform: Galdones, Cepada and Gaston performed 4 reps, the rest 3.
- Test-order drift checked and clean: r(test minute, jump height) = −0.16.
- Z-scores are within-squad, not population norms. Bands are N1 Lab internal reference
  ranges for women's indoor volleyball on dual force plates, impulse–momentum method.
