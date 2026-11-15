# VALD Metric Dictionary (N1 interpretation)

How N1 reads each VALD system. Metric names match VALD Hub / ForceDecks export headers so queries line up with table columns. When a column name differs in the data, search for the closest match and state the mapping you used.

## ForceDecks (dual force plates, 1000 Hz)

### Countermovement Jump (CMJ). Primary readiness and profiling test.

The CMJ is split into outcome, strategy and kinetic layers. N1 never reports jump height alone.

| Layer | Metric (export header) | What it tells us | Fatigue behaviour |
|---|---|---|---|
| Outcome | Jump Height (Imp-Mom) [cm] | Net output. Use impulse-momentum, not flight time. | Moves last. Often preserved under fatigue because athletes change strategy. |
| Outcome | Peak Power / BM [W/kg] | Relative power. Profiling metric. | Moderate sensitivity. |
| Strategy | RSI-modified [m/s] (mRSI) | Jump height / contraction time. Efficiency of the SSC. | Most sensitive single fatigue marker in N1 practice. |
| Strategy | Flight Time:Contraction Time (FT:CT) | Same construct as mRSI. Use as cross-check. | Drops with fatigue. |
| Strategy | Contraction Time [ms] | Total movement time from unweighting to take-off. | Lengthens under fatigue. |
| Strategy | Eccentric Duration [ms] | Time spent loading. | Lengthens under fatigue. Key "hidden" fatigue signal. |
| Strategy | Countermovement Depth [cm] | Depth of the dip. | Deepening plus longer ecc duration = compensation strategy. |
| Kinetic (ecc) | Eccentric Braking RFD [N/s] | How fast the athlete arrests the downward movement. | Very sensitive. High CV. Needs athlete-specific SWC. |
| Kinetic (ecc) | Eccentric Peak Force [N], Eccentric Mean Force | Braking capacity. | Drops with residual fatigue. |
| Kinetic (ecc) | Eccentric Peak Velocity [m/s] | Speed into the dip. | Context for braking metrics. |
| Kinetic (con) | Concentric Peak Force [N], Concentric Mean Force | Propulsive force. | Moderate. |
| Kinetic (con) | Concentric Impulse [N s], Concentric Impulse-100ms [N s] | Early propulsive impulse. | Propulsive impulse shifts before jump height under congested schedules. |
| Kinetic (con) | Concentric Peak Velocity [m/s] | Take-off speed. | Moderate. |
| Asymmetry | Concentric Impulse % (Asym), P2 Concentric Impulse % (Asym), Eccentric Mean Force % (Asym), Concentric Mean Force % (Asym), Eccentric Deceleration Impulse % (Asym) | Inter-limb load sharing during a bilateral task. | Read the trend and direction, not a single value. |
| Body mass | BW [KG] | Bodyweight on the plate. | Track. A drop of more than 2% inside a week flags hydration or energy availability. |

N1 reading order for a CMJ: (1) mRSI and FT:CT, (2) Eccentric Duration and Contraction Time, (3) Eccentric Braking RFD and Eccentric Mean Force, (4) Concentric Impulse, (5) Jump Height, (6) asymmetries, (7) bodyweight.

Interpretation pattern library:

- **Height held, mRSI down, ecc duration up.** Classic "strategy compensation". The athlete is buying the same height with more time. Neuromuscular fatigue. Reduce jump volume and eccentric load. Do not wait for height to drop.
- **Height down, mRSI down, braking RFD down.** True output fatigue. Downgrade session intensity. Retest in 24 to 48 h.
- **Height up, mRSI flat, depth up.** Not a positive adaptation by default. Check if the athlete is jumping deeper and slower. Coach cue issue, not readiness.
- **mRSI up, ecc duration down, height flat.** Improved SSC efficiency. Positive. Often the first sign a plyometric block is working.
- **Asymmetry direction flips between sessions.** Measurement noise or technique. Do not act. Act on asymmetry that is persistent and same-direction across 3 or more sessions.

### Squat Jump (SJ)
Concentric-only. Pair with CMJ to compute the **Eccentric Utilisation Ratio (EUR) = CMJ height / SJ height**. EUR near 1.0 means poor SSC use. Volleyball attackers typically sit above 1.1.

### Drop Jump (DJ) and Hop Test
- **RSI = Jump Height / Contact Time.** Reactive strength. Fast SSC (< 250 ms ground contact).
- Hop Test: Mean RSI over repeated hops. Ankle-dominant stiffness. Bilateral and single leg. Useful for calf-Achilles return-to-play and for middle blockers who load repeated approach-jumps.
- Watch contact time first. An athlete who "passes" RSI with long contact times is not doing a fast-SSC task.

### Single-Leg CMJ (SLCMJ)
The best ForceDecks test for limb asymmetry because each limb does the full task. Compare L vs R jump height, concentric impulse, ecc decel impulse and peak landing force.

### Isometric Mid-Thigh Pull (IMTP)
- **Peak Force [N]** and **Peak Force / BM [N/kg]**. Maximal strength anchor.
- **Force at 50, 100, 200 ms** and **RFD 0–100, 0–200 ms**. Early force. Higher CV than peak force. Use for trend not single comparisons.
- **Dynamic Strength Index (DSI) = CMJ Concentric Peak Force / IMTP Peak Force.**
  - DSI < 0.60 to 0.70: strong but cannot express it fast. Bias ballistic and plyometric work.
  - DSI > 0.80: fast but strength-limited. Bias maximal strength.
  - 0.70 to 0.80: balanced. Train concurrently.
- Standardise knee angle (125–145°) and hip angle (140–150°) or results are not comparable across sessions.

### Landing and Quiet Stand
Landing: peak landing force / BM and time to stabilisation. Quiet Stand: centre of pressure path. Use in return-to-play, not in daily readiness.

## NordBord (eccentric knee flexor strength)

- **Max Force [N]** per leg during the Nordic hamstring exercise. Also **Force / BM**.
- **Asymmetry % = (Stronger − Weaker) / Stronger × 100.**
- Reference cut-points widely used from the soccer and AFL literature: absolute eccentric force under ~337 N and between-limb imbalance ≥15% were associated with higher hamstring strain risk (Timmins 2016, Opar 2015). Treat these as screening flags, not predictions. Our population is lighter, so always also report N/kg.
- Repeated-rep fatigue: compare rep 1 vs best rep to judge effort quality.

## ForceFrame (isometric hip and shoulder)

- Hip adduction / abduction at 45° or 60° hip flexion. **Add:Abd ratio** below ~0.8 to 0.9, or a drop over 15% from baseline, flags groin overload (Thorborg / Esteve style). Volleyball blockers and liberos load adductors in lateral shuffles.
- Shoulder IR / ER at 90° abduction. **ER:IR ratio** target ~0.75 to 1.0. Hitting arm vs non-hitting arm comparison is expected to differ. Track the hitting arm against its own baseline, not against the other arm.
- Hip flexion / extension and knee flexion / extension when a test protocol exists.

## Dynamo (handheld dynamometry, isometric force and ROM)

- Peak force and ROM per joint and side. Ankle dorsiflexion ROM (knee-to-wall or seated), plantar flexion force, shoulder rotation ROM (GIRD screen: hitting-arm IR deficit > 18–20° vs non-hitting side, or total arc deficit > 5°).
- Handheld means tester-dependent. Same tester, same position, every time.

## SmartSpeed (timing gates and reaction)

- Sprint splits, change-of-direction (505, pro-agility), reactive agility.
- For volleyball, short-range (5 m) acceleration and lateral reactive tasks matter more than 20 m+ splits.

## VALD Norms

VALD Norms benchmarks a result against VALD's population database by sport, level, sex and age (the database spans millions of tests across device lines). N1 uses Norms for **context** in reports and recruitment. N1 does **not** use Norms for readiness decisions. Readiness is always the athlete against their own baseline.

## Reliability rules of thumb

Typical between-session CV on force plates (trained athletes, standardised protocol):

- Jump height, peak power, peak force, IMTP peak force: ~2 to 5%.
- mRSI, FT:CT, contraction time, eccentric duration: ~4 to 8%.
- Eccentric braking RFD, IMTP RFD and time-specific forces: ~8 to 15% or worse.
- Asymmetry indices: highly variable. Absolute differences of a few % are often noise.

The data decides. Always compute the athlete's own CV where enough baseline data exists (see analysis-methods.md).
