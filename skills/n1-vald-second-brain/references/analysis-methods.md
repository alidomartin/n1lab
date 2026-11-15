# N1 Analysis Methods

The statistical rules N1 applies to VALD data. Use these before any interpretation.

## 1. The N1 principle

N = 1. Every athlete is their own control. Squad averages describe the team. They never make a decision about an individual.

## 2. Baselines

- **Minimum baseline:** 3 valid sessions in a non-fatigued state (start of week, after a rest day). Under 3, label results "provisional".
- **Rolling baseline:** mean of the last 6 to 8 valid sessions, excluding the current session and excluding any session already flagged red.
- **Season-reset rule:** rebuild the baseline after an off-season, an injury layoff of more than 14 days, or a bodyweight change above 5%.
- **Trial selection:** use the mean of the best 2 of 3 trials per session for readiness. Use the best trial for profiling and max-capacity reports. Say which one you used.

## 3. Noise and meaningful change

- **Coefficient of Variation (CV%)** = SD / mean × 100 over baseline sessions.
- **Smallest Worthwhile Change (SWC)** = 0.2 × between-athlete SD (squad level) or 0.5 × within-athlete CV (individual level, N1 default).
- **Typical Error (TE)** = SD of differences between repeated tests / √2.
- A change is **real** only when it exceeds both the SWC and the TE (or CV). If it is above SWC but inside the noise, report it as "unclear".

## 4. Flags

Z-score against the athlete's rolling baseline: z = (today − baseline mean) / baseline SD.

| Band | z-score | Meaning | Action |
|---|---|---|---|
| Green | z > −1.0 | Within normal variation. | Train as planned. |
| Amber | −1.5 < z ≤ −1.0, or change > SWC and > CV on a priority metric | Accumulating fatigue or a strategy change. | Modify. Cut jump volume or eccentric load. Retest next session. |
| Red | z ≤ −1.5 on mRSI or 2+ priority metrics amber at once | Meaningful neuromuscular decrement. | Reduce load. Conversation with coach and physio. Retest in 24–48 h. |

Priority metrics for volleyball readiness: mRSI, Eccentric Duration, Contraction Time, Eccentric Braking RFD, Concentric Impulse, Jump Height. A single amber on a high-CV metric (braking RFD) alone does not trigger action.

Direction matters. For durations (contraction time, eccentric duration) an **increase** is the negative direction. Flip the sign before banding.

## 5. Asymmetry

- Asymmetry % for bilateral tests: report the VALD index as exported and the side (L or R).
- Act only on **persistent** asymmetry. Rule: same direction, above the athlete's own asymmetry CV, in at least 3 consecutive sessions.
- Separate test-specific thresholds. A 10% gap on SLCMJ height is not the same signal as a 10% gap on bilateral concentric impulse.
- In volleyball, take-off leg dominance in the approach is expected. Compare to the athlete's own baseline asymmetry before calling it a problem.

## 6. Small-N and hierarchical models

Early season and new athletes have few data points. N1 uses partial pooling:

- Hierarchical (multilevel) models, e.g. `brms` in R: `metric ~ 1 + time + (1 + time | athlete)`.
- The athlete estimate borrows strength from the squad when the athlete has little data. It moves toward the athlete's own data as sessions accumulate.
- Report credible intervals. Phrase results as probabilities: "84% probability mRSI is below baseline".
- Avoid magnitude-based inference language. Use Bayesian posterior probabilities or standard frequentist CIs.

## 7. Position-specific thresholds

Volleyball positions load differently. A single squad-level alert threshold is structurally inappropriate. Build thresholds per athlete first, per position second, squad last. High-intensity jumps above 50 cm are a stronger fatigue driver than total jump count, so pair VALD trends with jump-load data when available.

## 8. Fatigue time course

CMJ performance after strenuous exercise generally recovers inside 72 h. Peak height tracks recovery better than peak power. Testing at the same time of day, at least 24 h after the last high-load session where possible, gives the cleanest readiness read. Match-day +1 values are expected to dip. Compare MD+1 to previous MD+1, not to a fresh Monday.

## 9. Data quality checks (run first, every time)

1. Bodyweight stable within the session (weighing phase).
2. No trials with countermovement depth wildly outside the athlete's range (> 2 SD). Likely a technique fault.
3. Arms: hands-on-hips vs arm swing must be consistent across sessions. Check tags.
4. Duplicate tests on the same day: keep the one tagged for readiness or the earliest.
5. Missing ExternalId: match on name only after confirming no duplicate names.
6. Units: force in N, time in ms or s (exports mix). Normalise before any ratio.

State every exclusion and why.
